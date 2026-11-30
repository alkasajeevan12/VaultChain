"""VaultChain: Decentralized Document Integrity Infrastructure (Streamlit App)."""

import streamlit as st

from config.settings import CORE_SUBTITLE, CORE_TITLE
from core.blockchain import Blockchain
from ui.login import render_login
from ui.sidebar import render_sidebar
from ui.styles import inject_glassmorphism_css
from ui.tabs.analytics import render_analytics_tab
from ui.tabs.ledger import render_ledger_tab
from ui.tabs.verify_assets import render_verify_tab


def main() -> None:
    """Application entrypoint handling RBAC session routing and tab navigation."""
    st.set_page_config(
        page_title="VaultChain | Decentralized Document Integrity",
        page_icon="🛡️",
        layout="wide",
    )
    inject_glassmorphism_css()

    user = st.session_state.get("user")
    if user is None:
        render_login()
        return

    blockchain = Blockchain()
    render_sidebar(user)

    st.markdown(
        f"<div class='vc-brand-title' style='font-size:1.95rem;'>{CORE_TITLE}</div>"
        f"<div class='vc-brand-subtitle' style='margin-bottom:1.1rem;'>"
        f"{CORE_SUBTITLE} | NODE: {user.role}</div>",
        unsafe_allow_html=True,
    )

    tab_verify, tab_ledger, tab_analytics = st.tabs(
        ["VERIFY ASSETS", "BLOCKCHAIN LEDGER", "NODE ANALYTICS"]
    )

    with tab_verify:
        render_verify_tab(blockchain, user)

    with tab_ledger:
        render_ledger_tab(blockchain, user)

    with tab_analytics:
        render_analytics_tab(blockchain)


if __name__ == "__main__":
    main()
