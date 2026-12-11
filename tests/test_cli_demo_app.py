from __future__ import annotations

import io
import json
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

from provsci.cli import build_parser, main
from provsci.net import is_loopback_url, urlopen
from provsci.product_app import ProductHandler
from provsci.paths import resolve_demo_input, resolve_web_root


class CliDemoAppTests(unittest.TestCase):
    def test_parser_exposes_demo_and_app(self) -> None:
        parser = build_parser()
        demo = parser.parse_args(["demo", "--output", "/tmp/out"])
        self.assertEqual(demo.command, "demo")
        self.assertEqual(demo.output, "/tmp/out")
        app = parser.parse_args(["app", "--host", "127.0.0.1", "--port", "4177"])
        self.assertEqual(app.command, "app")
        self.assertEqual(app.port, 4177)

    def test_demo_runs_builtin_example(self) -> None:
        input_path = resolve_demo_input()
        self.assertTrue(input_path.is_file())
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "demo-out"
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                code = main(["demo", "--output", str(output)])
            self.assertEqual(code, 0)
            text = buffer.getvalue()
            self.assertIn("ProvSci demo finished", text)
            self.assertIn("candidates:", text)
            self.assertIn("gold:", text)
            summary = json.loads((output / "summary.json").read_text(encoding="utf-8"))
            self.assertGreater(summary["total_candidates"], 0)
            self.assertTrue((output / "all.jsonl").is_file())

    def test_app_health_endpoint_via_product_handler(self) -> None:
        ProductHandler.web_root = resolve_web_root()
        server = ThreadingHTTPServer(("127.0.0.1", 0), ProductHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{server.server_address[1]}"
            with urlopen(f"{base}/api/health", timeout=5) as response:
                payload = json.load(response)
            self.assertTrue(payload["ok"])
            self.assertTrue(is_loopback_url(base))
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)

    def test_app_command_invokes_serve(self) -> None:
        with patch("provsci.product_app.serve_product_app", return_value=0) as mocked:
            code = main(["app", "--host", "127.0.0.1", "--port", "4199"])
        self.assertEqual(code, 0)
        mocked.assert_called_once_with(host="127.0.0.1", port=4199, web_root=None)


if __name__ == "__main__":
    unittest.main()
