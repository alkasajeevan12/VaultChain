# VaultChain: Decentralized Document Integrity Infrastructure

VaultChain is a Python & Streamlit proof-of-integrity blockchain application designed to prevent digital document forgery using SHA-256 cryptographic fingerprinting, append-only block chaining, Role-Based Access Control (RBAC), Dual-Asset Comparison, full-chain Integrity Auditing, and real-time Node Analytics.

## Project Structure

```text
VaultChain/
├── app.py                      # Streamlit entrypoint & RBAC routing
├── run_app.py                  # Convenience launcher script
├── requirements.txt            # Python dependencies
├── config/
│   └── settings.py             # Paths, constants, RBAC roles & accounts
├── core/
│   ├── hashing.py              # Streaming SHA-256 file & byte hashing
│   ├── blockchain.py           # Block, Blockchain ledger & Integrity Audit Engine
│   ├── verification.py         # Document certification & Dual-Asset Comparison
│   ├── auth.py                 # RBAC authentication & permission checks
│   └── analytics.py            # Operational metrics, type distribution & activity
├── ui/
│   ├── styles.py               # Light glassmorphism CSS theme
│   ├── login.py                # Authenticate Vault login gate
│   ├── sidebar.py              # Network Terminal sidebar
│   └── tabs/
│       ├── verify_assets.py    # Primary & Comparison Asset Nodes
│       ├── ledger.py           # Searchable ledger, Integrity Audit & JSON export
│       └── analytics.py        # System Analytics KPIs, bar chart & recent log
├── data/
│   └── blockchain_data.json    # Persistent append-only JSON ledger
├── uploads/                    # Staged uploaded assets
└── tests/                      # Unit tests (unittest)
```

## Setup & Run

1. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

2. **Launch VaultChain:**
   ```powershell
   python run_app.py
   ```
   Or directly with Streamlit:
   ```powershell
   streamlit run app.py
   ```

3. **Run unit tests:**
   ```powershell
   python -m unittest discover -s tests -v
   ```

## Default RBAC Node Accounts

| Role | Username | Passcode | Capabilities |
|---|---|---|---|
| **Admin** | `administrator` (or `admin`) | `admin123` | Certify assets, cross-compare, audit chain integrity, view analytics, export blocks |
| **Registrar** | `registrar` | `registrar123` | Certify assets, cross-compare, view ledger & analytics, export blocks |
| **Auditor** | `auditor` | `auditor123` | Read-only hash lookup, cross-compare, audit chain integrity, view analytics, export blocks |
