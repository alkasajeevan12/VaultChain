"""Operational metrics and distribution analytics for the VaultChain ledger."""

from collections import Counter
from datetime import datetime
from typing import Any, Dict, List

from core.blockchain import Blockchain
from core.hashing import extract_file_type


def get_operational_metrics(
    blockchain: Blockchain, recent_limit: int = 10
) -> Dict[str, Any]:
    """Compute real-time operational metrics from the blockchain ledger."""
    verified_blocks = [b for b in blockchain.chain if b.index != 0]
    total_bytes = sum(max(0, b.file_size) for b in verified_blocks)
    total_kb = round(total_bytes / 1024, 2)

    type_counts: Counter = Counter()
    for block in verified_blocks:
        doc_type = block.file_type.upper() if block.file_type else extract_file_type(
            block.document_name
        )
        type_counts[doc_type] += 1

    sorted_distribution = dict(sorted(type_counts.items(), key=lambda item: item[0]))

    recent_rows: List[Dict[str, Any]] = []
    for block in reversed(verified_blocks[-recent_limit:]):
        dt = datetime.fromtimestamp(block.timestamp)
        doc_type = block.file_type.upper() if block.file_type else extract_file_type(
            block.document_name
        )
        recent_rows.append(
            {
                "Block": f"#{block.index}",
                "Time": dt.strftime("%H:%M:%S"),
                "Document": block.document_name,
                "Type": doc_type,
                "Size (KB)": round(block.file_size / 1024, 2),
                "Status": "Verified",
            }
        )

    return {
        "total_verified_documents": len(verified_blocks),
        "blockchain_height": len(blockchain.chain),
        "total_data_secured_kb": total_kb,
        "type_distribution": sorted_distribution,
        "recent_activity": recent_rows,
    }
