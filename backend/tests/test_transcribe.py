"""M2: transcription job lifecycle, end to end via the HTTP API + worker."""
import struct
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient  # noqa: E402

from main import app  # noqa: E402
from services import transcription_service  # noqa: E402


def _write_wav(path: Path, duration: float = 6.0, sample_rate: int = 8000) -> Path:
    n_frames = int(duration * sample_rate)
    data = b""
    for i in range(n_frames):
        v = int(14000 * (i % 50) / 50)
        data += struct.pack("<h", v)
    byte_rate = sample_rate * 2
    fmt = struct.pack("<HHIIHH", 1, 1, sample_rate, byte_rate, 2, 16)
    hdr = (
        b"RIFF" + struct.pack("<I", 36 + len(data)) + b"WAVEfmt "
        + struct.pack("<I", 16) + fmt + b"data" + struct.pack("<I", len(data))
    )
    path.write_bytes(hdr + data)
    return path


@pytest.fixture(scope="module")
def wav(tmp_path_factory):
    return _write_wav(tmp_path_factory.mktemp("audio") / "speech.wav", duration=6.0)


def test_job_lifecycle_completes(wav, tmp_path):
    with TestClient(app) as client:
        resp = client.post("/api/v1/transcribe/", json={"audio_path": str(wav), "name": "speech.wav"})
        assert resp.status_code == 201, resp.text
        body = resp.json()
        job_id = body["job_id"]
        assert body["status"] == "queued"

        # The worker is disabled by env; process synchronously.
        transcription_service.process_now(job_id)

        resp = client.get(f"/api/v1/transcribe/{job_id}")
        assert resp.status_code == 200
        job = resp.json()
        assert job["status"] == "complete"
        assert job["progress"] == 1.0
        assert job["segments_count"] >= 1
        assert job["words_count"] >= 10
        assert job["detected_language"] == "en"

        resp = client.get(f"/api/v1/transcribe/{job_id}/transcript")
        assert resp.status_code == 200
        transcript = resp.json()
        assert transcript["job_id"] == job_id
        assert transcript["status"] == "complete"
        assert len(transcript["words"]) == job["words_count"]
        starts = [w["start"] for w in transcript["words"]]
        assert starts == sorted(starts)
        for w in transcript["words"]:
            assert 0.0 <= w["start"] < w["end"] <= 6.0


def test_job_with_invalid_path_rejected():
    with TestClient(app) as client:
        resp = client.post("/api/v1/transcribe/", json={"audio_path": "/definitely/not/here.wav"})
        assert resp.status_code == 400


def test_transcript_not_ready_while_queued(wav):
    with TestClient(app) as client:
        resp = client.post("/api/v1/transcribe/", json={"audio_path": str(wav)})
        assert resp.status_code == 201
        job_id = resp.json()["job_id"]
        resp = client.get(f"/api/v1/transcribe/{job_id}/transcript")
        assert resp.status_code == 409


def test_missing_job_returns_404():
    with TestClient(app) as client:
        resp = client.get("/api/v1/transcribe/does-not-exist")
        assert resp.status_code == 404


def test_failed_job_surfaces_message(tmp_path, monkeypatch):
    engine_wav = _write_wav(tmp_path / "speech.wav", duration=4.0)

    from engines import transcription_engine

    class BrokenEngine(transcription_engine.TranscriptionEngine):
        name = "broken"

        def is_available(self):
            return False, "broken engine test"

        def transcribe(self, audio_path, model_size="tiny", language="auto", on_progress=None):
            raise transcription_engine.EngineUnavailableError("broken engine test")

    monkeypatch.setattr("services.transcription_service.get_engine", lambda: BrokenEngine())

    with TestClient(app) as client:
        resp = client.post("/api/v1/transcribe/", json={"audio_path": str(engine_wav)})
        assert resp.status_code == 201
        job_id = resp.json()["job_id"]
        transcription_service.process_now(job_id)
        resp = client.get(f"/api/v1/transcribe/{job_id}")
        job = resp.json()
        assert job["status"] == "failed"
        assert job["error"] == "broken engine test"
        assert "Traceback" not in str(job["error"])


def test_restart_requeues_interrupted_jobs(wav, monkeypatch):
    from database import get_conn

    monkeypatch.setattr(transcription_service, "_queue", [])
    with TestClient(app) as client:
        resp = client.post("/api/v1/transcribe/", json={"audio_path": str(wav)})
        assert resp.status_code == 201
        job_id = resp.json()["job_id"]

    # Simulate a process that died after claiming the job.
    with get_conn() as conn:
        conn.execute(
            "UPDATE transcription_jobs SET status = 'processing', progress = 0.4 WHERE id = ?",
            (job_id,),
        )

    count = transcription_service.resume_pending_jobs()
    assert count >= 1
    assert job_id in transcription_service._queue
    assert transcription_service.get_job(job_id)["status"] == "queued"
    transcription_service._queue.remove(job_id)
    transcription_service.process_now(job_id)
    assert transcription_service.get_job(job_id)["status"] == "complete"


def test_large_v3_turbo_is_an_accepted_model():
    assert transcription_service._normalise_model("large-v3-turbo") == "large-v3-turbo"
