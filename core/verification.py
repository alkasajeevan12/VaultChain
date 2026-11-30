"""Document certification, lookup, and Dual-Asset Comparison Protocol."""

import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional, Union

from core.blockchain import Blockchain
from core.hashing import extract_file_type, generate_hash, generate_hash_from_bytes


def verify_document(
    blockchain: Blockchain,
    file_path: Optional[Union[str, Path]] = None,
    file_bytes: Optional[bytes] = None,
    filename: Optional[str] = None,
    actor: str = "system",
    read_only: bool = False,
) -> Dict[str, Any]:
    """Verify or certify a document against the blockchain ledger.

    Supports either a file path on disk or raw bytes + filename.
    When ``read_only`` is True (e.g., Auditor role), uncertified documents are
    reported without mutating the ledger.
    """
    if file_bytes is not None:
        doc_hash = generate_hash_from_bytes(file_bytes)
        doc_name = filename or "uploaded_document"
        file_size = len(file_bytes)
    elif file_path is not None:
        path_obj = Path(file_path)
        doc_hash = generate_hash(path_obj)
        doc_name = filename or path_obj.name
        file_size = os.path.getsize(path_obj)
    else:
        raise ValueError("Either file_path or file_bytes must be provided.")

    file_type = extract_file_type(doc_name)
    is_verified, existing_block = blockchain.is_document_verified(doc_hash)

    if is_verified and existing_block is not None:
        ts = datetime.fromtimestamp(existing_block.timestamp).strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        return {
            "status": "already_verified",
            "message": (
                f"Document already exists in blockchain!\n\n"
                f"Document: {existing_block.document_name}\n"
                f"Block: #{existing_block.index}\n"
                f"Verified on: {ts}\n"
                f"Hash: {doc_hash}"
            ),
            "hash": doc_hash,
            "block_index": existing_block.index,
            "document_name": existing_block.document_name,
            "timestamp": ts,
        }

    if read_only:
        return {
            "status": "not_found",
            "message": (
                f"Read-only audit complete: Document is NOT registered on the ledger.\n\n"
                f"Document: {doc_name}\n"
                f"Hash: {doc_hash}"
            ),
            "hash": doc_hash,
            "block_index": None,
            "document_name": doc_name,
            "timestamp": None,
        }

    new_block = blockchain.add_block(
        document_hash=doc_hash,
        document_name=doc_name,
        file_size=file_size,
        file_type=file_type,
        verified_by=actor,
    )
    ts = datetime.fromtimestamp(new_block.timestamp).strftime("%Y-%m-%d %H:%M:%S")
    return {
        "status": "newly_verified",
        "message": (
            f"Document verified and added to blockchain!\n\n"
            f"Document: {doc_name}\n"
            f"Block: #{new_block.index}\n"
            f"Timestamp: {ts}\n"
            f"Hash: {doc_hash}"
        ),
        "hash": doc_hash,
        "block_index": new_block.index,
        "document_name": doc_name,
        "timestamp": ts,
    }


def compare_documents(hash1: str, hash2: str) -> Dict[str, Any]:
    """Cross-reference two SHA-256 digests under the Dual-Asset Comparison Protocol."""
    is_match = hash1 == hash2
    return {
        "match": is_match,
        "status": "MATCH" if is_match else "MISMATCH",
        "hash1": hash1,
        "hash2": hash2,
        "headline": (
            "Files are IDENTICAL - No tampering detected"
            if is_match
            else "FILES TAMPERED/ALTERED - Content has been modified!"
        ),
        "detail": (
            "Cryptographic fingerprints match exactly."
            if is_match
            else "The files have different content. Document integrity compromised."
        ),
    }
