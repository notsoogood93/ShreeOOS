"""Local-only HTTP client for the ShreeOOS backend.

Uses only the Python standard library (LibreOffice bundles Python without
``requests``). Security properties:

* Only loopback hosts are accepted.
* Redirects to non-loopback hosts are rejected — a compromised local service
  cannot bounce the extension onto the internet.
* No cookies, no credentials, no telemetry.
"""

from __future__ import annotations

import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from . import __version__
from .config import DEFAULT_API_URL, LOCAL_HOSTS, validate_api_url
from .errors import (
    ApiError,
    ConflictError,
    NotFoundError,
    OfflineError,
    ShreeOOSError,
    ValidationError,
)

MAX_RESPONSE_BYTES = 64 * 1024 * 1024
USER_AGENT = f"ShreeOOS-Writer/{__version__}"


class _LoopbackRedirectHandler(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: D401
        try:
            parsed = urlsplit(newurl)
        except ValueError:
            return None
        if parsed.hostname not in LOCAL_HOSTS:
            raise ValidationError(
                "The backend tried to redirect ShreeOOS Writer to a non-local "
                f"host ({parsed.hostname or 'unknown'}). The request was blocked."
            )
        return super().redirect_request(req, fp, code, msg, headers, newurl)


_OPENER = build_opener(_LoopbackRedirectHandler)


def _decode_error(exc: HTTPError) -> tuple[str, str | None]:
    code = None
    message = f"Backend returned HTTP {exc.code}."
    try:
        raw = exc.read(MAX_RESPONSE_BYTES)
        payload = json.loads(raw.decode("utf-8")) if raw else {}
        detail = payload.get("detail", payload) if isinstance(payload, dict) else payload
        if isinstance(detail, dict):
            message = str(detail.get("error") or detail.get("message") or message)
            code = detail.get("code")
        elif detail:
            message = str(detail)
    except (OSError, ValueError, UnicodeDecodeError):
        pass
    return message, code


class ApiClient:
    def __init__(self, base_url: str | None = None, timeout: float = 4.0):
        env_url = os.environ.get("SHREEOOS_API_URL")
        self.base_url = validate_api_url(base_url or env_url or DEFAULT_API_URL)
        self.timeout = max(0.5, min(float(timeout), 30.0))

    # -- transport ----------------------------------------------------- #
    def _request(self, method: str, path: str, payload: dict | None = None) -> dict:
        if "://" in path:
            raise ValidationError("Absolute backend URLs are not allowed; pass a path such as /health/.")
        if not path.startswith("/"):
            path = "/" + path
        url = self.base_url + path
        body = None
        headers = {
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        }
        if payload is not None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            headers["Content-Type"] = "application/json; charset=utf-8"
        req = Request(url, data=body, headers=headers, method=method)
        try:
            with _OPENER.open(req, timeout=self.timeout) as resp:
                raw = resp.read(MAX_RESPONSE_BYTES + 1)
                if len(raw) > MAX_RESPONSE_BYTES:
                    raise ApiError("Backend response is too large.", code="response_too_large")
                if not raw:
                    return {}
                return json.loads(raw.decode("utf-8"))
        except HTTPError as exc:
            message, code = _decode_error(exc)
            if exc.code == 404:
                raise NotFoundError(message, code or "not_found") from exc
            if exc.code == 409:
                raise ConflictError(message, code or "conflict") from exc
            raise ApiError(message, code or f"http_{exc.code}") from exc
        except (URLError, OSError) as exc:
            reason = getattr(exc, "reason", exc)
            raise OfflineError(
                "Cannot reach the ShreeOOS backend at "
                f"{self.base_url}. Start the desktop app/backend, then retry. ({reason})"
            ) from exc
        except ValidationError:
            raise
        except (ValueError, UnicodeDecodeError) as exc:
            raise ApiError("Backend returned invalid JSON.") from exc

    # -- endpoints ----------------------------------------------------- #
    def health(self) -> dict:
        return self._request("GET", "/health/")

    def list_languages(self) -> dict:
        return self._request("GET", "/api/v1/transcribe/languages")

    def list_models(self) -> dict:
        return self._request("GET", "/api/v1/models/")

    def start_model_download(self, model_size: str) -> dict:
        return self._request(
            "POST",
            f"/api/v1/models/{quote(str(model_size), safe='')}/download",
        )

    def model_download_status(self, model_size: str, job_id: str) -> dict:
        return self._request(
            "GET",
            f"/api/v1/models/{quote(str(model_size), safe='')}/download/{quote(str(job_id), safe='')}",
        )

    def list_jobs(self, limit: int = 100, status: str | None = None) -> dict:
        query = {"limit": max(1, min(int(limit), 500))}
        if status:
            query["status"] = status
        data = self._request("GET", "/api/v1/transcribe/?" + urlencode(query))
        # The current backend returns {"jobs": [...]}; tolerate a bare list
        # from older builds and wrap it for the dialog.
        if isinstance(data, list):
            return {"jobs": data, "count": len(data)}
        if isinstance(data, dict):
            return data
        raise ApiError("Backend returned an unexpected job list.")

    def create_job(
        self,
        audio_path: str,
        name: str | None = None,
        model_size: str = "tiny",
        language: str = "auto",
    ) -> dict:
        if not audio_path:
            raise ShreeOOSError("Choose an audio file first.", code="invalid_request")
        return self._request(
            "POST",
            "/api/v1/transcribe/",
            {
                "audio_path": str(audio_path),
                "name": name,
                "model_size": model_size,
                "language": language,
            },
        )

    def get_job(self, job_id: str) -> dict:
        return self._request("GET", f"/api/v1/transcribe/{quote(str(job_id), safe='')}")

    def cancel_job(self, job_id: str) -> dict:
        return self._request("POST", f"/api/v1/transcribe/{quote(str(job_id), safe='')}/cancel")

    def get_transcript(self, job_id: str) -> dict:
        return self._request("GET", f"/api/v1/transcribe/{quote(str(job_id), safe='')}/transcript")

    def stream_url(self, audio_path: str) -> str:
        return self.base_url + "/api/v1/audio/stream?" + urlencode({"path": audio_path})
