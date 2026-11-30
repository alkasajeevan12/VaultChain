"""Tests for document verification, RBAC read-only lookup, and Dual-Asset Comparison."""

import tempfile
import unittest
from pathlib import Path

from core.blockchain import Blockchain
from core.verification import compare_documents, verify_document


class TestVerification(unittest.TestCase):
    def test_verify_new_and_duplicate_document(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bc = Blockchain(storage_file=Path(tmpdir) / "ledger.json")

            res1 = verify_document(
                bc, file_bytes=b"hello world", filename="sample.txt", actor="registrar"
            )
            self.assertEqual(res1["status"], "newly_verified")
            self.assertEqual(res1["block_index"], 1)

            res2 = verify_document(
                bc, file_bytes=b"hello world", filename="copy.txt", actor="registrar"
            )
            self.assertEqual(res2["status"], "already_verified")
            self.assertEqual(res2["block_index"], 1)
            self.assertEqual(len(bc.chain), 2)

    def test_auditor_read_only_does_not_mutate_ledger(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bc = Blockchain(storage_file=Path(tmpdir) / "ledger.json")
            res = verify_document(
                bc,
                file_bytes=b"unregistered file",
                filename="audit.pdf",
                actor="auditor",
                read_only=True,
            )
            self.assertEqual(res["status"], "not_found")
            self.assertEqual(len(bc.chain), 1)

    def test_compare_documents(self) -> None:
        same = compare_documents("abc", "abc")
        self.assertTrue(same["match"])
        self.assertEqual(same["status"], "MATCH")

        diff = compare_documents("abc", "def")
        self.assertFalse(diff["match"])
        self.assertEqual(diff["status"], "MISMATCH")


if __name__ == "__main__":
    unittest.main()
