"""Tests for launching an installed backend (no real process is started)."""

from shreeoos_writer import backend_launcher as bl


def test_explicit_command_is_used(tmp_path, monkeypatch):
    exe = tmp_path / "ShreeOOS.exe"
    exe.write_text("", encoding="utf-8")
    monkeypatch.delenv("SHREEOOS_BACKEND_CMD", raising=False)
    monkeypatch.setenv("SHREEOOS_HOME", str(tmp_path / "nowhere"))
    candidates = bl.find_candidates("http://127.0.0.1:8765", f'"{exe}" --flag')
    assert candidates
    assert candidates[0].command == (str(exe), "--flag")


def test_environment_command_wins(tmp_path, monkeypatch):
    env_exe = tmp_path / "env.exe"
    cfg_exe = tmp_path / "cfg.exe"
    env_exe.write_text("", encoding="utf-8")
    cfg_exe.write_text("", encoding="utf-8")
    monkeypatch.setenv("SHREEOOS_BACKEND_CMD", str(env_exe))
    candidates = bl.find_candidates("http://127.0.0.1:8765", str(cfg_exe))
    assert candidates[0].command == (str(env_exe),)
    assert candidates[1].command == (str(cfg_exe),)


def test_finds_venv_backend_next_to_home(tmp_path, monkeypatch):
    backend = tmp_path / "backend"
    python = backend / ".venv" / "bin" / "python"
    python.parent.mkdir(parents=True)
    python.write_text("", encoding="utf-8")
    (backend / "main.py").write_text("", encoding="utf-8")
    monkeypatch.setenv("SHREEOOS_HOME", str(tmp_path))
    monkeypatch.delenv("SHREEOOS_BACKEND_CMD", raising=False)
    candidates = bl.find_candidates("http://127.0.0.1:9999")
    venv = [c for c in candidates if c.cwd == str(backend)]
    assert venv
    assert venv[0].command[:3] == (str(python), "-m", "uvicorn")
    assert "9999" in venv[0].command


def test_healthy_backend_is_not_started(monkeypatch):
    monkeypatch.setattr(bl, "is_healthy", lambda *a, **k: True)
    called = []
    monkeypatch.setattr(bl, "find_candidates", lambda *a: called.append(1) or [])
    result = bl.ensure_backend("http://127.0.0.1:8765")
    assert result.running is True
    assert result.started is False
    assert called == []


def test_missing_backend_returns_actionable_message(monkeypatch):
    monkeypatch.setattr(bl, "is_healthy", lambda *a, **k: False)
    monkeypatch.setattr(bl, "find_candidates", lambda *a: [])
    result = bl.ensure_backend("http://127.0.0.1:8765")
    assert result.running is False
    assert "not installed" in result.message
    assert "models" in result.message


def test_starts_candidate_and_waits_for_health(monkeypatch):
    candidate = bl.Candidate(command=("backend.exe",), cwd=None, label="backend.exe")
    spawned = []
    monkeypatch.setattr(bl, "is_healthy", lambda *a, **k: False)
    monkeypatch.setattr(bl, "find_candidates", lambda *a: [candidate])
    monkeypatch.setattr(bl, "_spawn", lambda c, u: spawned.append(c))
    monkeypatch.setattr(bl, "wait_until_healthy", lambda *a, **k: True)
    result = bl.ensure_backend("http://127.0.0.1:8765")
    assert result.running is True
    assert result.started is True
    assert spawned == [candidate]
    assert result.command == ("backend.exe",)


def test_started_but_unready_is_reported(monkeypatch):
    candidate = bl.Candidate(command=("backend.exe",), cwd=None, label="backend.exe")
    monkeypatch.setattr(bl, "is_healthy", lambda *a, **k: False)
    monkeypatch.setattr(bl, "find_candidates", lambda *a: [candidate])
    monkeypatch.setattr(bl, "_spawn", lambda c, u: None)
    monkeypatch.setattr(bl, "wait_until_healthy", lambda *a, **k: False)
    result = bl.ensure_backend("http://127.0.0.1:8765", timeout=0.1)
    assert result.running is False
    assert result.started is True
    assert "did not become ready" in result.message


def test_spawn_failure_falls_through_to_message(monkeypatch):
    candidate = bl.Candidate(command=("missing.exe",), cwd=None, label="missing.exe")
    monkeypatch.setattr(bl, "is_healthy", lambda *a, **k: False)
    monkeypatch.setattr(bl, "find_candidates", lambda *a: [candidate])

    def fail(*args, **kwargs):
        raise OSError("permission denied")

    monkeypatch.setattr(bl, "_spawn", fail)
    result = bl.ensure_backend("http://127.0.0.1:8765")
    assert result.running is False
    assert "permission denied" in result.message
