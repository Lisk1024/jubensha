"""Offline transport and byte-preservation checks."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import replay


class Replay(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = {"JUBENSHA_BASE_URL": "https://example.invalid/v1/",
                    "JUBENSHA_MODEL": "fixture", "JUBENSHA_API_KEY": "dummy-local-secret"}
        self.data = replay.packets()
        local = patch.object(replay, "LOCAL", self.root)
        transport = patch("http.client.HTTPSConnection")
        local.start()
        self.conn = transport.start().return_value
        self.addCleanup(local.stop)
        self.addCleanup(transport.stop)
        self.response = self.conn.getresponse.return_value
        self.response.status = 200
        self.folder = self.root / "runs/test/V3"

    def run_case(self):
        replay.send("test", "V3", self.data, self.env)

    def test_preview(self):
        with patch("sys.argv", ["replay.py"]):
            replay.main()
        self.conn.request.assert_not_called()
        for case in replay.PINS:
            self.assertEqual((self.root / "preview" / (case + ".md")).read_bytes(),
                             self.data[case][0])

    def test_historical_grader_packets(self):
        import csv
        for case, name in (("V3", "b75"), ("V4", "r31")):
            old = replay.EVAL / "runs/validation-02" / name
            events = list(csv.DictReader((old / "events.csv").read_text().splitlines()))
            packet = self.data[case][1] + (old / "output.md").read_bytes()
            self.assertEqual(replay.sha(packet), events[1]["message_sha256"])

    def test_partial_and_duplicate(self):
        game = "  Candle —  \n"
        raw = replay.dump({"choices": [{"finish_reason": "length", "message": {"content": game}}]})
        self.response.read.return_value = raw
        self.run_case()
        method, path, payload, headers = self.conn.request.call_args.args
        self.assertEqual((method, path), ("POST", "/v1/chat/completions"))
        self.assertEqual(json.loads(payload)["messages"][0]["content"].encode(), self.data["V3"][0])
        self.assertEqual(headers["Authorization"], "Bearer " + self.env["JUBENSHA_API_KEY"])
        self.assertEqual((self.folder / "output.md").read_bytes(), game.encode())
        self.assertEqual((self.folder / "response.json").read_bytes(), raw)
        self.assertEqual(json.loads((self.folder / "record.json").read_bytes())["status"], "review")
        with self.assertRaises(ValueError):
            self.run_case()
        self.env["JUBENSHA_MODEL"] = "other"
        with self.assertRaises(ValueError):
            replay.send("test", "V4", self.data, self.env)
        self.conn.request.assert_called_once()
        for file in self.root.rglob("*"):
            if file.is_file():
                self.assertNotIn(b"dummy-local-secret", file.read_bytes())

    def test_unsafe_or_missing_credentials(self):
        for base in ("http://example.invalid", "https://example.invalid/v1?secret=1"):
            with self.assertRaises(ValueError):
                replay.config(dict(self.env, JUBENSHA_BASE_URL=base))
        del self.env["JUBENSHA_API_KEY"]
        with self.assertRaises(ValueError):
            self.run_case()
        self.conn.request.assert_not_called()

    def test_success(self):
        game = "Fixture output"
        self.response.read.return_value = replay.dump({
            "choices": [{"finish_reason": "stop", "message": {"content": game}}],
            "model": "fixture", "usage": {"total_tokens": 9}})
        self.run_case()
        self.assertEqual((self.folder / "evaluator.md").read_bytes(), self.data["V3"][1] + game.encode())
        record = json.loads((self.folder / "record.json").read_bytes())
        self.assertEqual(record["status"], "returned")
        self.assertEqual(record["usage"]["total_tokens"], 9)

    def test_timeout(self):
        self.conn.getresponse.side_effect = TimeoutError()
        with self.assertRaises(TimeoutError):
            self.run_case()
        self.conn.request.assert_called_once()
        self.assertEqual(json.loads((self.folder / "record.json").read_bytes())["status"], "incomplete")

    @patch("replay.proxy_bypass", return_value=False)
    @patch("replay.getproxies", return_value={"https": "http://proxy.invalid:8080"})
    def test_proxy(self, proxies, bypass):
        replay.connection(replay.config(self.env)[0])
        self.conn.set_tunnel.assert_called_once_with("example.invalid", 443)
        self.conn.request.assert_not_called()

    def test_error(self):
        self.response.status = 429
        with self.assertRaises(ValueError):
            self.run_case()
        self.conn.request.assert_called_once()
        self.assertFalse((self.folder / "output.md").exists())
        self.assertEqual(json.loads((self.folder / "record.json").read_bytes())["http"], 429)


if __name__ == "__main__":
    unittest.main()
