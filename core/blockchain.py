"""Proof-of-integrity blockchain ledger and Integrity Audit Engine."""

import hashlib
import json
import os
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union

from config.settings import (
    GENESIS_DOCUMENT_NAME,
    GENESIS_HASH_PAYLOAD,
    GENESIS_TIMESTAMP,
    LEDGER_FILE,
)


class Block:
    """Immutable block containing a document fingerprint and chain link."""

    def __init__(
        self,
        index: int,
        timestamp: float,
        document_hash: str,
        document_name: str,
        previous_hash: str,
        file_size: int = 0,
        file_type: str = "",
        verified_by: str = "system",
        block_hash: Optional[str] = None,
    ) -> None:
        self.index = index
        self.timestamp = timestamp
        self.document_hash = document_hash
        self.document_name = document_name
        self.previous_hash = previous_hash
        self.file_size = file_size
        self.file_type = file_type
        self.verified_by = verified_by
        # Preserve loaded hash so the audit engine can detect historical tampering
        self.hash = block_hash if block_hash is not None else self.calculate_hash()

    def calculate_hash(self) -> str:
        """Compute deterministic SHA-256 hash incorporating index, timestamp, document hash, and previous hash."""
        data = (
            str(self.index)
            + str(self.timestamp)
            + self.document_hash
            + self.previous_hash
        )
        return hashlib.sha256(data.encode("utf-8")).hexdigest()

    def to_dict(self) -> Dict[str, Union[int, float, str]]:
        """Serialize block fields to a JSON-compatible dictionary."""
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "document_hash": self.document_hash,
            "document_name": self.document_name,
            "previous_hash": self.previous_hash,
            "file_size": self.file_size,
            "file_type": self.file_type,
            "verified_by": self.verified_by,
            "hash": self.hash,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Union[int, float, str]]) -> "Block":
        """Deserialize a block dictionary without overwriting its stored hash."""
        return cls(
            index=int(data["index"]),
            timestamp=float(data["timestamp"]),
            document_hash=str(data["document_hash"]),
            document_name=str(data["document_name"]),
            previous_hash=str(data["previous_hash"]),
            file_size=int(data.get("file_size", 0)),
            file_type=str(data.get("file_type", "")),
            verified_by=str(data.get("verified_by", "system")),
            block_hash=str(data["hash"]) if "hash" in data else None,
        )


class Blockchain:
    """Append-only JSON-backed blockchain ledger with full-chain integrity auditing."""

    def __init__(self, storage_file: Union[str, Path] = LEDGER_FILE) -> None:
        self.storage_file = Path(storage_file)
        self.chain: List[Block] = self.load_chain()

    def create_genesis_block(self) -> Block:
        """Create the deterministic genesis block anchoring the ledger."""
        return Block(
            index=0,
            timestamp=GENESIS_TIMESTAMP,
            document_hash=GENESIS_HASH_PAYLOAD,
            document_name=GENESIS_DOCUMENT_NAME,
            previous_hash="0",
            file_size=0,
            file_type="GENESIS",
            verified_by="SYSTEM",
        )

    def add_block(
        self,
        document_hash: str,
        document_name: str,
        file_size: int = 0,
        file_type: str = "",
        verified_by: str = "system",
    ) -> Block:
        """Append a newly certified document block and persist the ledger."""
        previous_block = self.chain[-1]
        new_block = Block(
            index=len(self.chain),
            timestamp=time.time(),
            document_hash=document_hash,
            document_name=document_name,
            previous_hash=previous_block.hash,
            file_size=file_size,
            file_type=file_type,
            verified_by=verified_by,
        )
        self.chain.append(new_block)
        self.save_chain()
        return new_block

    def is_document_verified(self, document_hash: str) -> Tuple[bool, Optional[Block]]:
        """Check whether a document hash already exists in the ledger."""
        for block in self.chain[1:]:
            if block.document_hash == document_hash:
                return True, block
        return False, None

    def search_blocks(self, query: str) -> List[Block]:
        """Return non-genesis blocks matching a document name or hash substring."""
        normalized = query.strip().lower()
        blocks = [block for block in self.chain if block.index != 0]
        if not normalized:
            return blocks
        return [
            block
            for block in blocks
            if normalized in block.document_name.lower()
            or normalized in block.document_hash.lower()
            or normalized in block.hash.lower()
        ]

    def verify_chain(self) -> Tuple[bool, List[str]]:
        """Validate every block's hash and recursive chain link."""
        issues: List[str] = []
        if not self.chain:
            return False, ["Blockchain ledger is empty (missing Genesis block)."]

        genesis = self.chain[0]
        if genesis.index != 0 or genesis.previous_hash != "0":
            issues.append("Block #0 (Genesis) metadata is invalid.")
        if genesis.hash != genesis.calculate_hash():
            issues.append("Block #0 (Genesis) hash mismatch — root tampered.")

        for position in range(1, len(self.chain)):
            current = self.chain[position]
            previous = self.chain[position - 1]

            if current.index != position:
                issues.append(
                    f"Block #{current.index} sequence mismatch (expected index {position})."
                )
            if current.hash != current.calculate_hash():
                issues.append(
                    f"Block #{current.index} ({current.document_name}) hash mismatch — block data tampered."
                )
            if current.previous_hash != previous.hash:
                issues.append(
                    f"Block #{current.index} ({current.document_name}) previous_hash link broken."
                )

        return len(issues) == 0, issues

    def save_chain(self) -> None:
        """Persist the entire chain to the JSON ledger file."""
        self.storage_file.parent.mkdir(parents=True, exist_ok=True)
        chain_data = [block.to_dict() for block in self.chain]
        temp_path = self.storage_file.with_suffix(".tmp")
        with open(temp_path, "w", encoding="utf-8") as f:
            json.dump(chain_data, f, indent=2)
        os.replace(temp_path, self.storage_file)

    def load_chain(self) -> List[Block]:
        """Load chain from JSON storage, or initialize and persist a fresh genesis chain."""
        if self.storage_file.exists():
            try:
                with open(self.storage_file, "r", encoding="utf-8") as f:
                    chain_data = json.load(f)
                if isinstance(chain_data, list) and chain_data:
                    return [Block.from_dict(item) for item in chain_data]
            except (OSError, ValueError, KeyError, TypeError):
                pass
        fresh_chain = [self.create_genesis_block()]
        self.chain = fresh_chain
        self.save_chain()
        return fresh_chain
