"""Tests for SHA-256 hashing utilities."""

import tempfile
import unittest
from pathlib import Path

from core.hashing import extract_file_type, generate_hash, generate_hash_from_bytes


class TestHashing(unittest.TestCase):
    def test_file_and_byte_hash_match(self) -> None:
        payload = b"VaultChain cryptographic integrity test payload"
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "contract.pdf"
            path.write_bytes(payload)

            file_digest = generate_hash(path)
            bytes_digest = generate_hash_from_bytes(payload)

            self.assertEqual(len(file_digest), 64)
            self.assertEqual(file_digest, bytes_digest)

    def test_single_byte_tampering_changes_hash(self) -> None:
        original = generate_hash_from_bytes(b"Certificate #1001")
        tampered = generate_hash_from_bytes(b"Certificate #1002")
        self.assertNotEqual(original, tampered)

    def test_extract_file_type(self) -> None:
        self.assertEqual(extract_file_type("cyberlaw 3.pdf"), "PDF")
        self.assertEqual(extract_file_type("MIM Level 1.png"), "PNG")
        self.assertEqual(extract_file_type("README"), "OTHER")


if __name__ == "__main__":
    unittest.main()
