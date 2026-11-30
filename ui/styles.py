"""Glassmorphism CSS styling for VaultChain."""

import streamlit as st


def inject_glassmorphism_css() -> None:
    """Inject custom CSS for the light glassmorphism UI theme."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            color: #1e293b;
        }

        .stApp {
            background: radial-gradient(circle at 15% 20%, #f8fafc 0%, #eef2f6 45%, #e2e8f0 100%);
        }

        section[data-testid="stSidebar"] {
            background: rgba(248, 250, 252, 0.85);
            backdrop-filter: blur(16px);
            border-right: 1px solid rgba(15, 23, 42, 0.08);
        }

        .vc-brand-title {
            font-size: 2.1rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            color: #1e293b;
            margin-bottom: 0.15rem;
        }

        .vc-brand-subtitle {
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.24em;
            color: #64748b;
            text-transform: uppercase;
            margin-bottom: 1.5rem;
        }

        .vc-glass-card {
            background: rgba(255, 255, 255, 0.72);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(15, 23, 42, 0.09);
            border-radius: 16px;
            padding: 1.4rem 1.6rem;
            box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
            margin-bottom: 1rem;
        }

        .vc-node-header {
            font-size: 0.92rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            color: #334155;
            text-transform: uppercase;
            margin-bottom: 0.15rem;
        }

        .vc-node-sub {
            font-size: 0.8rem;
            color: #64748b;
            margin-bottom: 0.75rem;
        }

        .vc-role-pill {
            display: inline-block;
            width: 100%;
            text-align: center;
            padding: 0.45rem 0.75rem;
            border-radius: 8px;
            background: rgba(226, 232, 240, 0.75);
            border: 1px solid rgba(15, 23, 42, 0.12);
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.1em;
            color: #1e293b;
            margin: 0.6rem 0;
        }

        .vc-terminal-box {
            background: rgba(241, 245, 249, 0.85);
            border: 1px solid rgba(15, 23, 42, 0.08);
            border-radius: 10px;
            padding: 0.8rem 0.9rem;
            font-size: 0.82rem;
            color: #475569;
            margin: 0.65rem 0 1rem 0;
        }

        .vc-metric-card {
            background: rgba(255, 255, 255, 0.75);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(15, 23, 42, 0.09);
            border-radius: 14px;
            padding: 1.1rem 1.3rem;
            box-shadow: 0 6px 20px rgba(15, 23, 42, 0.05);
        }

        .vc-metric-label {
            font-size: 0.8rem;
            font-weight: 600;
            color: #64748b;
            margin-bottom: 0.35rem;
        }

        .vc-metric-value {
            font-size: 1.9rem;
            font-weight: 700;
            color: #0f172a;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 0.5rem;
            background: rgba(255, 255, 255, 0.55);
            padding: 0.35rem;
            border-radius: 12px;
            border: 1px solid rgba(15, 23, 42, 0.08);
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 9px;
            padding: 0.45rem 1.1rem;
            font-weight: 600;
            font-size: 0.82rem;
            letter-spacing: 0.06em;
        }

        .stButton > button {
            border-radius: 10px;
            font-weight: 600;
            letter-spacing: 0.04em;
            border: 1px solid rgba(15, 23, 42, 0.14);
        }

        code {
            font-family: 'JetBrains Mono', monospace;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
