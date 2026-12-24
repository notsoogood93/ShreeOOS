"""Tests for the explicit, local-only model downloader.

The real downloader is replaced with a fake that writes the two files the
backend uses to decide a snapshot is complete.
"""

from __future__ import annotations

import time

import pytest

from config import settings
from services import model_download_service as svc


@pytest.fixture(autouse=True)
def isolated_models(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "models_dir", tmp_path)
    monkeypatch.setattr(svc, "_jobs", {})
    yield tmp_path


def _wait(job_id: str, model: str, timeout: float = 5.0) -> dict:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        result = svc.status(model, job_id)
        assert result is not None
        if result["status"] in ("complete", "failed"):
            return result
        time.sleep(0.01)
    raise AssertionError("download did not finish")


def test_download_writes_model_and_reports_complete(monkeypatch, isolated_models):
    calls = []

    def fake_download(model, target):
        calls.append((model, target))
        (target / "model.bin").write_bytes(b"x" * 32)
        (target / "config.json").write_text("{}", encoding="utf-8")

    monkeypatch.setattr(svc, "_download_snapshot", fake_download)
    started = svc.start("tiny")
    assert started["status"] in ("running", "complete")
    finished = _wait(started["job_id"], "tiny")
    assert finished["status"] == "complete"
    assert finished["error"] is None
    assert svc.is_installed("tiny")
    assert calls and calls[0][0] == "tiny"


def test_failed_download_is_not_installed(monkeypatch):
    def fail(model, target):
        (target / "partial.bin").write_bytes(b"x")
        raise RuntimeError("network down")

    monkeypatch.setattr(svc, "_download_snapshot", fail)
    started = svc.start("base")
    finished = _wait(started["job_id"], "base")
    assert finished["status"] == "failed"
    assert "network down" in (finished["error"] or "")
    assert not svc.is_installed("base")
    assert not (settings.models_dir / "whisper-base").exists()


def test_download_is_deduplicated(monkeypatch):
    gate = __import__("threading").Event()

    def slow(model, target):
        gate.wait(2)
        (target / "model.bin").write_bytes(b"x")

    monkeypatch.setattr(svc, "_download_snapshot", slow)
    first = svc.start("small")
    second = svc.start("small")
    assert first["job_id"] == second["job_id"]
    gate.set()
    _wait(first["job_id"], "small")


def test_installed_model_returns_complete_without_download(monkeypatch):
    d = settings.models_dir / "whisper-tiny"
    d.mkdir(parents=True)
    (d / "model.bin").write_bytes(b"x")
    called = []
    monkeypatch.setattr(svc, "_download_snapshot", lambda *a: called.append(a))
    result = svc.start("tiny")
    assert result["status"] == "complete"
    assert called == []


def test_rejects_unknown_model():
    with pytest.raises(svc.ModelDownloadError):
        svc.start("enormous")


def test_api_starts_and_reports_download(monkeypatch, isolated_models):
    from fastapi.testclient import TestClient

    from main import app

    monkeypatch.setattr(
        svc,
        "_download_snapshot",
        lambda model, target: (target / "model.bin").write_bytes(b"x"),
    )
    client = TestClient(app)
    started = client.post("/api/v1/models/small/download")
    assert started.status_code == 202
    job_id = started.json()["job_id"]
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        body = client.get(f"/api/v1/models/small/download/{job_id}").json()
        if body["status"] in ("complete", "failed"):
            break
        time.sleep(0.01)
    assert body["status"] == "complete"
    assert body["size_kb"] >= 0


def test_api_rejects_unknown_model():
    from fastapi.testclient import TestClient

    from main import app

    client = TestClient(app)
    resp = client.post("/api/v1/models/giant/download")
    assert resp.status_code == 400
