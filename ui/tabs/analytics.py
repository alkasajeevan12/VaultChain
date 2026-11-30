"""Node Analytics tab displaying operational metrics, distribution, and recent activity."""

import streamlit as st

from core.analytics import get_operational_metrics
from core.blockchain import Blockchain


def render_analytics_tab(blockchain: Blockchain) -> None:
    """Render System Analytics KPIs, document type chart, and recent ledger activity."""
    st.subheader("System Analytics")

    metrics = get_operational_metrics(blockchain)

    col1, col2, col3 = st.columns(3, gap="medium")
    with col1:
        st.markdown(
            f"""
            <div class="vc-metric-card">
                <div class="vc-metric-label">Total Verified Documents</div>
                <div class="vc-metric-value">{metrics['total_verified_documents']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""
            <div class="vc-metric-card">
                <div class="vc-metric-label">Blockchain Height</div>
                <div class="vc-metric-value">{metrics['blockchain_height']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f"""
            <div class="vc-metric-card">
                <div class="vc-metric-label">Total Data Secured</div>
                <div class="vc-metric-value">{metrics['total_data_secured_kb']:.2f} KB</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 1.2rem;'></div>", unsafe_allow_html=True)
    st.markdown("**Document Type Distribution**")

    distribution = metrics["type_distribution"]
    if distribution:
        st.bar_chart(distribution, color="#334155")
    else:
        st.info("No verified documents yet. Certify assets in VERIFY ASSETS to populate distribution analytics.")

    st.markdown("**Recent Activity**")
    if metrics["recent_activity"]:
        st.dataframe(
            metrics["recent_activity"],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.caption("No recent document certifications recorded.")
