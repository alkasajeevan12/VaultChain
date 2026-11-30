"""Convenience launcher for VaultChain Streamlit application."""

import subprocess
import sys
from pathlib import Path


def main() -> int:
    """Launch Streamlit server for app.py using the active Python interpreter."""
    app_path = Path(__file__).resolve().parent / "app.py"
    return subprocess.call([sys.executable, "-m", "streamlit", "run", str(app_path)])


if __name__ == "__main__":
    raise SystemExit(main())
