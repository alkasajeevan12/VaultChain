"""Network Terminal sidebar component."""

import streamlit as st

from config.settings import RELAY_VERSION
from core.auth import UserSession, get_role_info


def render_sidebar(user: UserSession) -> None:
    """Render the Network Terminal status panel and session controls."""
    role_info = get_role_info(user.role)

    with st.sidebar:
        st.markdown(
            "<div style='font-size:1.15rem; font-weight:700; letter-spacing:0.08em; "
            "color:#1e293b; margin-bottom:0.2rem;'>NETWORK<br/>TERMINAL</div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            f"<div class='vc-role-pill'>AUTHORIZED NODE: {role_info['label']}</div>",
            unsafe_allow_html=True,
        )

        status_msg = (
            "System operational. All transactions are being logged to the immutable ledger."
            if role_info["can_certify"]
            else "Read-only audit terminal active. Chain verification and monitoring enabled."
        )
        st.markdown(
            f"<div class='vc-terminal-box'>{status_msg}</div>",
            unsafe_allow_html=True,
        )

        st.caption(f"**Operator:** {user.display_name}")
        st.caption(role_info["description"])
        st.divider()

        st.markdown(
            f"""
            - **Connection:** Encrypted
            - **Protocol:** SHA-256
            - **Relay:** `{RELAY_VERSION}`
            """
        )

        st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)
        if st.button("TERMINATE SESSION", use_container_width=True):
            st.session_state.pop("user", None)
            st.rerun()
