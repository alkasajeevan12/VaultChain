"""SHA-256 cryptographic fingerprinting utilities."""

import hashlib
from pathlib import Path
from typing import Union

CHUNK_SIZE = 65536


def generate_hash(file_path: Union[str, Path]) -> str:
    """Compute the SHA-256 hexadecimal digest for a file on disk."""
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as file:
        while chunk := file.read(CHUNK_SIZE):
            sha256.update(chunk)
    return sha256.hexdigest()


def generate_hash_from_bytes(data: bytes) -> str:
    """Compute the SHA-256 hexadecimal digest for an in-memory byte buffer."""
    return hashlib.sha256(data).hexdigest()


def extract_file_type(filename: str) -> str:
    """Extract normalized uppercase file extension (e.g. PDF, PNG) from a filename."""
    suffix = Path(filename).suffix.lstrip(".").upper()
    return suffix if suffix else "OTHER"
