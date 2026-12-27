"""Offline transport checks. No model calls."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import dispatch_auto as auto


class Delivery(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        relay = patch.object(auto.dispatch.tempfile, "mkdtemp", return_value=temp.name)
        relay.start()
        self.addCleanup(relay.stop)
        roles = (auto.dispatch.EVAL / "roles.md").read_text()
        self.prefix = (roles.split("## Common instruction\n\n")[1].split("\n##")[0].strip() + "\n\n").encode()
        self.settings = auto.profile()

    def send(self, data):
        return auto.prepare(self.settings, "a09", data)["message"]

    def test_at_limit(self):
        data = self.prefix.ljust(auto.PAGE_BYTES, b"a")
        self.assertIn("message.in", self.send(data))
        self.assertEqual((self.folder / "message.in").read_bytes(), data)
        self.assertFalse(list(self.folder.glob("page-*")))

    def test_over_limit(self):
        data = self.prefix.ljust(auto.PAGE_BYTES + 1, b"a")
        message = self.send(data)
        self.assertIn("page-0002", message)
        self.assertNotIn("message.in", message)
        self.assertNotIn("a" * 100, message)
        parts = sorted(self.folder.glob("page-*"))
        self.assertEqual(b"".join(p.read_bytes() for p in parts), data)

    def test_unicode_long_line_and_crlf(self):
        data = b"a" * 7999 + ("🕯中文" * 8000 + "\r\nend").encode()
        chunks = list(auto.pages(data))
        self.assertTrue(all(0 < len(c) <= auto.PAGE_BYTES for c in chunks))
        self.assertEqual("".join(c.decode() for c in chunks), data.decode())

    def test_line_break(self):
        data = b"a" * 5999 + b"\n" + b"b" * 3000
        self.assertEqual(next(auto.pages(data)), data[:6000])

    def test_reject_bad_input(self):
        for packet in (b"wrong", self.prefix + b"\xff"):
            with self.assertRaises(ValueError):
                self.send(packet)

    def test_reject_dropped_page(self):
        with patch.object(auto, "pages", return_value=[b"partial"]):
            with self.assertRaisesRegex(ValueError, "verification failed"):
                self.send(self.prefix + b"x" * 10000)


if __name__ == "__main__":
    unittest.main()
