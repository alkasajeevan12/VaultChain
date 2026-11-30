"""Blockchain Ledger browser, Integrity Audit Engine, and block JSON export."""

import json
from datetime import datetime

import streamlit as st

from core.auth import UserSession, has_permission
from core.blockchain import Blockchain
from core.hashing import extract_file_type


def render_ledger_tab(blockchain: Blockchain, user: UserSession) -> None:
    """Render searchable blockchain ledger, integrity audit engine, and block exporter."""
    can_audit = has_permission(user.role, "can_audit")

    search_col, audit_col = st.columns([3, 1], gap="medium")
    with search_col:
        query = st.text_input(
            "Search ledger by document name or hash",
            placeholder="Search ledger by document name or hash...",
        )

    with audit_col:
        st.markdown("<div style='height: 1.7rem;'></div>", unsafe_allow_html=True)
        audit_clicked = st.button(
            "Check Integrity",
            use_container_width=True,
            disabled=not can_audit,
            help="Admin or Auditor role required to execute full-chain audit."
            if not can_audit
            else "Validate every block hash and previous_hash link in the ledger.",
        )

    if audit_clicked and can_audit:
        is_valid, issues = blockchain.verify_chain()
        if is_valid:
            st.success("Blockchain integrity verified. All blocks are secure.")
        else:
            st.error("SECURITY ALERT: Blockchain integrity check failed!")
            for issue in issues:
                st.warning(issue)

    matching_blocks = blockchain.search_blocks(query)
    show_genesis = st.checkbox("Include Genesis Block (#0)", value=False)

    display_blocks = list(reversed(matching_blocks))
    if show_genesis and not query.strip():
        display_blocks.append(blockchain.chain[0])

    if not display_blocks:
        st.info("No matching verified blocks found in the ledger.")
        return

    for block in display_blocks:
        ts_str = datetime.fromtimestamp(block.timestamp).strftime("%Y-%m-%d %H:%M:%S")
        doc_type = (
            block.file_type.upper()
            if block.file_type
            else extract_file_type(block.document_name)
        )
        size_kb = round(block.file_size / 1024, 2)

        with st.expander(f"Block #{block.index} - {block.document_name}"):
            c1, c2, c3 = st.columns(3)
            with c1:
                st.write(f"**Document:** {block.document_name}")
                st.write(f"**Timestamp:** {ts_str}")
            with c2:
                st.write(f"**Block Hash:** `{block.hash[:16]}...`")
                st.write(f"**Prev Hash:** `{block.previous_hash[:16]}...`")
            with c3:
                st.write(f"**Size:** {size_kb:.2f} KB")
                st.write(f"**Type:** {doc_type}")

            st.code(f"Document Hash: {block.document_hash}", language="text")

            if has_permission(user.role, "can_export"):
                st.download_button(
                    label="Export Block Data",
                    data=json.dumps(block.to_dict(), indent=2),
                    file_name=f"vaultchain_block_{block.index}.json",
                    mime="application/json",
                    key=f"export_block_{block.index}",
                )
