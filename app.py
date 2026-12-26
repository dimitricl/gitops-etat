"""Serves the files of public/, plus /healthz for Kubernetes and /version for the deployed commit."""
import os
import signal
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PUBLIC = Path(__file__).parent / "public"
HEADERS = {
    "Cache-Control": "no-cache",
    "Content-Security-Policy": "default-src 'self'; connect-src 'self' https://api.github.com; object-src 'none'; base-uri 'none'; frame-ancestors 'none'",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
}


class Handler(SimpleHTTPRequestHandler):
    timeout = 10  # drops clients that send nothing
    server_version = "site"
    sys_version = ""

    def send_head(self):
        text = {"/healthz": "ok", "/version": os.environ.get("GIT_SHA", "dev")}.get(self.path.partition("?")[0])
        if text is None:
            return super().send_head()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(text)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(text.encode())
        return None

    def list_directory(self, path):
        self.send_error(404)

    def end_headers(self):
        for name, value in HEADERS.items():
            self.send_header(name, value)
        super().end_headers()

    def log_message(self, format, *args):
        pass  # no visitor data in the logs


if __name__ == "__main__":
    # As PID 1, Python ignores SIGTERM unless told otherwise: Kubernetes would wait 30 s, then kill it.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    ThreadingHTTPServer(("", 8080), partial(Handler, directory=PUBLIC)).serve_forever()
