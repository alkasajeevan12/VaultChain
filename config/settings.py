"""Centralized configuration and RBAC definitions for VaultChain."""

import hashlib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# On Vercel containers the app root is read-only; use /tmp for writable state.
import os as _os
_tmp_data = Path("/tmp/vaultchain_data")
DATA_DIR = _tmp_data if _tmp_data.exists() or _os.environ.get("VERCEL") else BASE_DIR / "data"
UPLOADS_DIR = Path("/tmp/vaultchain_uploads") if _tmp_data.exists() or _os.environ.get("VERCEL") else BASE_DIR / "uploads"
LEDGER_FILE = DATA_DIR / "blockchain_data.json"

APP_TITLE = "VaultChain"
APP_SUBTITLE = "QUANTUM ASSET INTEGRITY"
CORE_TITLE = "VAULTCHAIN CORE"
CORE_SUBTITLE = "DECENTRALIZED DOCUMENT INTEGRITY INFRASTRUCTURE"
RELAY_VERSION = "v2.4.0-Secure"

ALLOWED_EXTENSIONS = ["txt", "pdf", "docx", "png", "jpg", "jpeg"]

# Deterministic Genesis timestamp so every fresh node starts with the same root hash
GENESIS_TIMESTAMP = 1700000000.0
GENESIS_HASH_PAYLOAD = "Genesis Block"
GENESIS_DOCUMENT_NAME = "Genesis"

ROLES = {
    "ADMIN": {
        "label": "ADMIN",
        "description": "Master control, full chain auditing, and historical analytics.",
        "can_certify": True,
        "can_compare": True,
        "can_audit": True,
        "can_view_ledger": True,
        "can_view_analytics": True,
        "can_export": True,
    },
    "REGISTRAR": {
        "label": "REGISTRAR",
        "description": "Document ingestion, asset certification, and cross-comparison.",
        "can_certify": True,
        "can_compare": True,
        "can_audit": False,
        "can_view_ledger": True,
        "can_view_analytics": True,
        "can_export": True,
    },
    "AUDITOR": {
        "label": "AUDITOR",
        "description": "Read-only access to verify document hashes and monitor chain health.",
        "can_certify": False,
        "can_compare": True,
        "can_audit": True,
        "can_view_ledger": True,
        "can_view_analytics": True,
        "can_export": True,
    },
}


def hash_passcode(passcode: str) -> str:
    """Return SHA-256 hex digest of a user passcode."""
    return hashlib.sha256(passcode.encode("utf-8")).hexdigest()


# Default RBAC accounts (passcodes stored as SHA-256 digests)
DEFAULT_USERS = {
    "administrator": {
        "display_name": "Administrator",
        "role": "ADMIN",
        "passcode_hash": hash_passcode("admin123"),
    },
    "admin": {
        "display_name": "Admin Node",
        "role": "ADMIN",
        "passcode_hash": hash_passcode("admin123"),
    },
    "registrar": {
        "display_name": "Registrar Node",
        "role": "REGISTRAR",
        "passcode_hash": hash_passcode("registrar123"),
    },
    "auditor": {
        "display_name": "Auditor Node",
        "role": "AUDITOR",
        "passcode_hash": hash_passcode("auditor123"),
    },
}
