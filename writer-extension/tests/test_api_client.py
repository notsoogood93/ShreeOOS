import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
from shreeoos_writer.api_client import ApiClient
from shreeoos_writer.errors import NotFoundError, ValidationError

PAYLOAD = {
    "job_id": "abc",
    "status": "complete",
    "name": "a.wav",
    "language": "mr",
    "duration_seconds": 1.0,
    "segments": [
        {
            "index": 0,
            "start": 0.0,
            "end": 1.0,
            "text": "मराठी",
            "words": [{"start": 0.0, "end": 1.0, "text": "मराठी"}],
        }
    ],
}


class Handler(BaseHTTPRequestHandler):
    calls = []

    def log_message(self, *_args):
        pass

    def _send(self, code, payload):
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        Handler.calls.append(("GET", self.path))
        if self.path == "/health/":
            self._send(200, {"status": "ok"})
        elif self.path.startswith("/api/v1/transcribe/abc/transcript"):
            self._send(200, PAYLOAD)
        elif self.path.startswith("/api/v1/transcribe/abc"):
            self._send(200, {"job_id": "abc", "status": "complete"})
        elif self.path.startswith("/api/v1/transcribe/zzz"):
            self._send(404, {"detail": {"error": "missing", "code": "not_found"}})
        elif self.path.startswith("/api/v1/transcribe"):
            self._send(200, [{"job_id": "abc"}])
        elif self.path.startswith("/api/v1/models/small/download/"):
            self._send(200, {"job_id": "dl1", "model": "small", "status": "complete"})
        elif self.path == "/redirect":
            self.send_response(302)
            self.send_header("Location", "http://example.com/")
            self.end_headers()
        else:
            self._send(404, {"detail": {"error": "missing", "code": "not_found"}})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length)
        if self.path == "/redirect":
            self.send_response(307)
            self.send_header("Location", "http://example.com/")
            self.end_headers()
            return
        Handler.calls.append(("POST", self.path, json.loads(body or b"{}")))
        if self.path == "/api/v1/models/small/download":
            self._send(202, {"job_id": "dl1", "model": "small", "status": "running"})
            return
        self._send(201, {"job_id": "abc", "status": "queued"})


@pytest.fixture()
def server():
    Handler.calls = []
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{httpd.server_port}", httpd
    finally:
        httpd.shutdown()
        thread.join(timeout=5)


def test_client_calls(server):
    base, _ = server
    client = ApiClient(base)
    assert client.health()["status"] == "ok"
    assert client.list_jobs()["jobs"][0]["job_id"] == "abc"
    assert client.get_job("abc")["status"] == "complete"
    created = client.create_job("/tmp/a.wav", name="a.wav", model_size="small", language="mr")
    assert created["status"] == "queued"
    transcript = client.get_transcript("abc")
    assert transcript["segments"][0]["text"] == "मराठी"
    assert any(call[0] == "POST" for call in Handler.calls)


def test_client_rejects_external(server):
    base, _ = server
    with pytest.raises(ValidationError):
        ApiClient("http://example.com")
    client = ApiClient(base)
    with pytest.raises(ValidationError):
        client._request("GET", "http://example.com/api")


def test_redirect_is_refused(server):
    base, _ = server
    client = ApiClient(base)
    with pytest.raises(ValidationError):
        client._request("GET", "/redirect")


def test_not_found(server):
    base, _ = server
    client = ApiClient(base)
    with pytest.raises(NotFoundError):
        client.get_job("zzz")


def test_model_download_calls(server):
    base, _ = server
    client = ApiClient(base)
    started = client.start_model_download("small")
    assert started["status"] == "running"
    status = client.model_download_status("small", "dl1")
    assert status["status"] == "complete"
    assert any(call[0] == "POST" and call[1] == "/api/v1/models/small/download" for call in Handler.calls)
