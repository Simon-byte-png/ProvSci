from __future__ import annotations

import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from provsci.net import is_loopback_url, urlopen


class _OKHandler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        pass

    def do_GET(self) -> None:  # noqa: N802
        body = b'{"ok": true}'
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class NetHelperTests(unittest.TestCase):
    def test_loopback_detection(self) -> None:
        self.assertTrue(is_loopback_url("http://127.0.0.1:4173/api/health"))
        self.assertTrue(is_loopback_url("http://localhost:8765/"))
        self.assertTrue(is_loopback_url("http://[::1]:80/"))
        self.assertFalse(is_loopback_url("https://api.openai.com/v1/models"))

    def test_urlopen_reaches_local_server_even_with_proxy_env(self) -> None:
        server = ThreadingHTTPServer(("127.0.0.1", 0), _OKHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f"http://127.0.0.1:{server.server_address[1]}/"
            with urlopen(url, timeout=5) as response:
                payload = json.load(response)
            self.assertEqual(payload, {"ok": True})
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)


if __name__ == "__main__":
    unittest.main()
