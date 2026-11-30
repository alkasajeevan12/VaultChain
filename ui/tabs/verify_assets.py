"""Verify Assets & Dual-Asset Comparison Protocol tab."""

import streamlit as st

from config.settings import ALLOWED_EXTENSIONS, UPLOADS_DIR
from core.auth import UserSession, has_permission
from core.blockchain import Blockchain
from core.hashing import generate_hash_from_bytes
from core.verification import compare_documents, verify_document


def _stage_upload(prefix: str, uploaded_file) -> None:
    """Persist a copy of an uploaded asset under uploads/ for audit traceability."""
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    target = UPLOADS_DIR / f"{prefix}_{uploaded_file.name}"
    target.write_bytes(uploaded_file.getvalue())


def render_verify_tab(blockchain: Blockchain, user: UserSession) -> None:
    """Render Primary Asset Node, Comparison Asset Node, and Cross-Comparison Protocol."""
    can_certify = has_permission(user.role, "can_certify")

    col1, col2 = st.columns(2, gap="large")
    file1_bytes = None
    file2_bytes = None
    file1_name = None
    file2_name = None

    with col1:
        st.markdown(
            "<div class='vc-node-header'>PRIMARY ASSET NODE</div>"
            "<div class='vc-node-sub'>Authorized digital fingerprint certification gateway.</div>",
            unsafe_allow_html=True,
        )
        uploaded_file1 = st.file_uploader(
            "Upload primary document",
            type=ALLOWED_EXTENSIONS,
            key="primary_asset_uploader",
            label_visibility="collapsed",
        )

        if uploaded_file1 is not None:
            file1_bytes = uploaded_file1.getvalue()
            file1_name = uploaded_file1.name
            _stage_upload("file1", uploaded_file1)

            action_label = (
                "Authenticate & Certify Asset"
                if can_certify
                else "Lookup Asset Fingerprint (Read-Only)"
            )
            if st.button(action_label, type="primary", use_container_width=True, key="btn_verify_primary"):
                result = verify_document(
                    blockchain=blockchain,
                    file_bytes=file1_bytes,
                    filename=file1_name,
                    actor=user.username,
                    read_only=not can_certify,
                )
                st.session_state["primary_verify_result"] = result

            stored = st.session_state.get("primary_verify_result")
            if stored and stored.get("hash") == generate_hash_from_bytes(file1_bytes):
                if stored["status"] == "already_verified":
                    st.info(f"Asset Authenticated (Already in Block #{stored['block_index']})")
                elif stored["status"] == "newly_verified":
                    st.success(f"Asset Authenticated (Certified in Block #{stored['block_index']})")
                else:
                    st.warning("Not yet registered on the ledger (Read-Only mode).")

    with col2:
        st.markdown(
            "<div class='vc-node-header'>COMPARISON ASSET NODE</div>"
            "<div class='vc-node-sub'>Cross-reference engine for deep document analysis.</div>",
            unsafe_allow_html=True,
        )
        uploaded_file2 = st.file_uploader(
            "Upload comparison document",
            type=ALLOWED_EXTENSIONS,
            key="comparison_asset_uploader",
            label_visibility="collapsed",
        )

        if uploaded_file2 is not None:
            file2_bytes = uploaded_file2.getvalue()
            file2_name = uploaded_file2.name
            _stage_upload("file2", uploaded_file2)

            hash2_preview = generate_hash_from_bytes(file2_bytes)
            is_known, known_block = blockchain.is_document_verified(hash2_preview)
            if is_known and known_block is not None:
                st.success(f"Scan Complete — Matches Certified Block #{known_block.index}")
            else:
                st.info("Scan Complete — Ready for Dual-Asset Cross-Comparison")

    with st.expander("Security Infrastructure Overview"):
        st.markdown(
            """
            - **SHA-256 Cryptographic Fingerprinting:** Computes an immutable 64-character hexadecimal digest directly from asset bytes.
            - **Append-Only Blockchain Ledger:** Every certified asset links recursively to the previous block hash (`index + timestamp + document_hash + previous_hash`).
            - **RBAC Authority Enforcement:** Only `ADMIN` and `REGISTRAR` nodes can append certified blocks; `AUDITOR` nodes operate strictly in read-only verification mode.
            - **Dual-Asset Comparison Protocol:** Real-time byte-level hash cross-referencing detects single-bit or single-pixel tampering.
            """
        )

    st.divider()

    if file1_bytes is not None and file2_bytes is not None:
        if st.button(
            "INITIATE CROSS-COMPARISON PROTOCOL",
            use_container_width=True,
            type="secondary",
        ):
            hash1 = generate_hash_from_bytes(file1_bytes)
            hash2 = generate_hash_from_bytes(file2_bytes)
            comparison = compare_documents(hash1, hash2)

            if comparison["match"]:
                st.success(comparison["headline"])
            else:
                st.error(comparison["headline"])
                st.warning(comparison["detail"])

            with st.expander("View Hash Details", expanded=True):
                st.code(
                    f"File 1 ({file1_name}) Hash: {comparison['hash1']}\n"
                    f"File 2 ({file2_name}) Hash: {comparison['hash2']}\n\n"
                    f"Status: {comparison['status']}",
                    language="text",
                )
    else:
        st.caption(
            "Upload both a Primary Asset and a Comparison Asset to activate the Dual-Asset Comparison Protocol."
        )
