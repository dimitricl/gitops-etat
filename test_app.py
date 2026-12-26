import tempfile
import threading
import unittest
from functools import partial
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from pathlib import Path

import app


def get(directory, path, method="GET"):
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(app.Handler, directory=directory))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        connection = HTTPConnection(*server.server_address, timeout=5)
        connection.request(method, path)
        response = connection.getresponse()
        return response, response.read().decode()
    finally:
        connection.close()
        server.shutdown()
        server.server_close()


class SiteTest(unittest.TestCase):
    def test_home_page_with_security_headers(self):
        response, body = get(app.PUBLIC, "/")
        self.assertEqual(response.status, 200)
        self.assertIn("<html", body)
        self.assertIn("default-src 'self'", response.headers["Content-Security-Policy"])
        self.assertIn("connect-src 'self' https://api.github.com;", response.headers["Content-Security-Policy"])

    def test_health_and_version(self):
        self.assertEqual(get(app.PUBLIC, "/healthz")[1], "ok")
        self.assertEqual(get(app.PUBLIC, "/version?x=1")[1], "dev")
        self.assertEqual(get(app.PUBLIC, "/version", "HEAD")[1], "")

    def test_unknown_outside_and_listing_are_refused(self):
        with tempfile.TemporaryDirectory() as root:
            (Path(root) / "folder").mkdir()
            for path in ("/missing", "/../app.py", "/%2e%2e/app.py", "/folder/", "/"):
                self.assertEqual(get(root, path)[0].status, 404, path)


if __name__ == "__main__":
    unittest.main()
