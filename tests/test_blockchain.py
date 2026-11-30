"""Tests for Blockchain ledger, persistence, search, and Integrity Audit Engine."""

import json
import tempfile
import unittest
from pathlib import Path

from core.blockchain import Blockchain


class TestBlockchain(unittest.TestCase):
    def test_genesis_initialization_and_chaining(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            ledger_path = Path(tmpdir) / "ledger.json"
            bc = Blockchain(storage_file=ledger_path)

            self.assertEqual(len(bc.chain), 1)
            self.assertEqual(bc.chain[0].index, 0)
            self.assertTrue(ledger_path.exists())

            b1 = bc.add_block("a" * 64, "doc1.pdf", file_size=2048, file_type="PDF")
            b2 = bc.add_block("b" * 64, "img1.png", file_size=4096, file_type="PNG")

            self.assertEqual(b1.previous_hash, bc.chain[0].hash)
            self.assertEqual(b2.previous_hash, b1.hash)

            is_valid, issues = bc.verify_chain()
            self.assertTrue(is_valid)
            self.assertEqual(issues, [])

    def test_audit_detects_tampered_block_data(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            ledger_path = Path(tmpdir) / "ledger.json"
            bc = Blockchain(storage_file=ledger_path)
            bc.add_block("a" * 64, "doc1.pdf", file_size=1024, file_type="PDF")
            bc.add_block("b" * 64, "doc2.pdf", file_size=1024, file_type="PDF")

            # Tamper directly with persisted JSON ledger
            raw = json.loads(ledger_path.read_text(encoding="utf-8"))
            raw[1]["document_hash"] = "f" * 64
            ledger_path.write_text(json.dumps(raw, indent=2), encoding="utf-8")

            reloaded = Blockchain(storage_file=ledger_path)
            is_valid, issues = reloaded.verify_chain()
            self.assertFalse(is_valid)
            self.assertTrue(any("Block #1" in issue for issue in issues))

    def test_search_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            ledger_path = Path(tmpdir) / "ledger.json"
            bc = Blockchain(storage_file=ledger_path)
            bc.add_block("1234abcd" + "0" * 56, "cyberlaw 3.pdf", file_size=500, file_type="PDF")
            bc.add_block("9999eeee" + "0" * 56, "MIM Level 1.png", file_size=600, file_type="PNG")

            self.assertEqual(len(bc.search_blocks("cyberlaw")), 1)
            self.assertEqual(len(bc.search_blocks("9999eeee")), 1)
            self.assertEqual(len(bc.search_blocks("")), 2)


if __name__ == "__main__":
    unittest.main()
