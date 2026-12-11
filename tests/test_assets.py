"""Offline tests for the asset validation boundary."""
import hashlib
import struct
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from assets import load_manifest, verify

class AssetTests(unittest.TestCase):
    def setUp(self):
        # Synthetic header fixture: tests metadata only, not a valid complete PNG.
        self.data = b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR" + struct.pack(">II", 10, 20)
        self.item = {"bytes": len(self.data), "git_blob": hashlib.sha1(
            ("blob %d\0" % len(self.data)).encode("ascii") + self.data).hexdigest(), "width": 10, "height": 20}

    def test_metadata(self):
        verify(self.data, self.item)

    def test_corruption(self):
        with self.assertRaises(ValueError):
            verify(self.data[:-1] + b"x", self.item)

    def test_length(self):
        with self.assertRaises(ValueError):
            verify(self.data + b"x", self.item)

    def test_dimensions(self):
        with self.assertRaises(ValueError):
            verify(self.data, {**self.item, "width": 11})

    def test_manifest(self):
        self.assertEqual(len(load_manifest()["assets"]), 6)

if __name__ == "__main__":
    unittest.main()
