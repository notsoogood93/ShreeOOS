from pathlib import Path

import pytest
from shreeoos_writer.config import Config, load_config, save_config, validate_api_url
from shreeoos_writer.errors import ValidationError


def test_validate_api_url_loopback_only():
    assert validate_api_url("http://127.0.0.1:8765") == "http://127.0.0.1:8765"
    assert validate_api_url("http://localhost:8765/") == "http://localhost:8765"
    assert validate_api_url("http://[::1]:8765") == "http://[::1]:8765"
    with pytest.raises(ValidationError):
        validate_api_url("http://example.com:8765")
    with pytest.raises(ValidationError):
        validate_api_url("file:///etc/passwd")
    with pytest.raises(ValidationError):
        validate_api_url("not a url")


def test_config_roundtrip(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("SHREEOOS_WRITER_CONFIG_DIR", str(tmp_path))
    config = Config()
    config.model_size = "small"
    config.language = "mr"
    config.font_family = "Noto Sans Devanagari"
    config.font_size = 13
    config.line_spacing = 1.4
    config.page_margins = {"top": 0.8, "bottom": 0.9, "left": 1.1, "right": 1.2}
    config.apply_page_margins = True
    save_config(config)
    loaded = load_config()
    assert loaded.model_size == "small"
    assert loaded.language == "mr"
    assert loaded.font_family == "Noto Sans Devanagari"
    assert loaded.font_size == 13
    assert loaded.line_spacing == 1.4
    assert loaded.page_margins["left"] == 1.1
    assert loaded.apply_page_margins is True


def test_config_ignores_corrupt_file(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("SHREEOOS_WRITER_CONFIG_DIR", str(tmp_path))
    (tmp_path / "config.json").write_text("{broken", encoding="utf-8")
    assert load_config().model_size == "small"


def test_config_rejects_external_url():
    with pytest.raises(ValidationError):
        Config(api_url="http://evil.example")


def test_backend_lifecycle_settings_roundtrip(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("SHREEOOS_WRITER_CONFIG_DIR", str(tmp_path))
    defaults = Config()
    assert defaults.auto_start_backend is True
    assert defaults.auto_download_models is True
    defaults.auto_start_backend = False
    defaults.auto_download_models = False
    defaults.backend_command = "  C:\\ShreeOOS\\backend\\.venv\\Scripts\\python.exe  "
    save_config(defaults)
    loaded = load_config()
    assert loaded.auto_start_backend is False
    assert loaded.auto_download_models is False
    assert loaded.backend_command.endswith("python.exe")


def test_config_accepts_large_v3_turbo():
    config = Config(model_size="large-v3-turbo")
    assert config.model_size == "large-v3-turbo"
