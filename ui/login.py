"""Authentication gate ('AUTHENTICATE VAULT') for VaultChain."""

import streamlit as st

from config.settings import APP_SUBTITLE, APP_TITLE
from core.auth import authenticate

SHIELD_SVG = """
<div style="text-align:center; margin-bottom: 0.6rem;">
  <svg width="52" height="52" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M12 2L4 5.5V11.5C4 16.8 7.4 21.6 12 23C16.6 21.6 20 16.8 20 11.5V5.5L12 2Z"
          fill="#475569" stroke="#1e293b" stroke-width="1.3"/>
    <path d="M12 2V23C16.6 21.6 20 16.8 20 11.5V5.5L12 2Z" fill="#94a3b8" opacity="0.55"/>
  </svg>
</div>
"""


def render_login() -> None:
    """Render the VaultChain RBAC login screen."""
    st.markdown("<div style='height: 3vh;'></div>", unsafe_allow_html=True)
    _, center_col, _ = st.columns([1, 1.4, 1])

    with center_col:
        st.markdown(SHIELD_SVG, unsafe_allow_html=True)
        st.markdown(
            f"<div style='text-align:center;'>"
            f"<div class='vc-brand-title'>{APP_TITLE.upper()}</div>"
            f"<div class='vc-brand-subtitle'>{APP_SUBTITLE}</div>"
            f"</div>",
            unsafe_allow_html=True,
        )

        with st.container(border=True):
            st.markdown(
                "<h3 style='text-align:center; letter-spacing:0.08em; margin-bottom:1rem;'>"
                "AUTHENTICATE VAULT</h3>",
                unsafe_allow_html=True,
            )

            with st.form("vault_login_form", clear_on_submit=False):
                username = st.text_input(
                    "USERNAME",
                    placeholder="e.g. administrator",
                )
                passcode = st.text_input(
                    "PASSCODE",
                    type="password",
                    placeholder="Enter node passcode",
                )
                submitted = st.form_submit_button(
                    "LOGIN", use_container_width=True, type="primary"
                )

                if submitted:
                    session = authenticate(username, passcode)
                    if session is not None:
                        st.session_state["user"] = session
                        st.rerun()
                    else:
                        st.error("Authentication failed: invalid username or passcode.")

        with st.expander("Available RBAC Node Accounts"):
            st.markdown(
                """
                | Role | Username | Passcode | Access Level |
                |---|---|---|---|
                | **Admin** | `administrator` | `admin123` | Full chain control, certification, auditing, analytics |
                | **Registrar** | `registrar` | `registrar123` | Document ingestion, certification, cross-comparison |
                | **Auditor** | `auditor` | `auditor123` | Read-only verification, integrity audit, analytics |
                """
            )
