"""Tests for RBAC authentication and Node Analytics metrics."""

import tempfile
import unittest
from pathlib import Path

from core.analytics import get_operational_metrics
from core.auth import authenticate, has_permission
from core.blockchain import Blockchain


class TestAuthAndAnalytics(unittest.TestCase):
    def test_rbac_authentication_and_permissions(self) -> None:
        admin = authenticate("administrator", "admin123")
        registrar = authenticate("registrar", "registrar123")
        auditor = authenticate("auditor", "auditor123")
        invalid = authenticate("administrator", "wrong")

        self.assertIsNotNone(admin)
        self.assertEqual(admin.role, "ADMIN")
        self.assertTrue(has_permission(admin.role, "can_certify"))
        self.assertTrue(has_permission(admin.role, "can_audit"))

        self.assertIsNotNone(registrar)
        self.assertTrue(has_permission(registrar.role, "can_certify"))
        self.assertFalse(has_permission(registrar.role, "can_audit"))

        self.assertIsNotNone(auditor)
        self.assertFalse(has_permission(auditor.role, "can_certify"))
        self.assertTrue(has_permission(auditor.role, "can_audit"))

        self.assertIsNone(invalid)

    def test_operational_metrics(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bc = Blockchain(storage_file=Path(tmpdir) / "ledger.json")
            bc.add_block("a" * 64, "doc1.pdf", file_size=2048, file_type="PDF")
            bc.add_block("b" * 64, "img1.png", file_size=1024, file_type="PNG")
            bc.add_block("c" * 64, "img2.png", file_size=1024, file_type="PNG")

            metrics = get_operational_metrics(bc)
            self.assertEqual(metrics["total_verified_documents"], 3)
            self.assertEqual(metrics["blockchain_height"], 4)
            self.assertEqual(metrics["total_data_secured_kb"], 4.0)
            self.assertEqual(metrics["type_distribution"], {"PDF": 1, "PNG": 2})
            self.assertEqual(len(metrics["recent_activity"]), 3)


if __name__ == "__main__":
    unittest.main()
