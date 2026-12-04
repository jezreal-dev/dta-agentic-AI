# Week 6: Pro Code — Environments, `.env` Config & `pytest`

> **Phase 1 — Building the Engine**  
> **Official Courseware:** [`mudit-khetan/eComMART/Week 6`](https://github.com/mudit-khetan/eComMART/tree/main/Week%206)  
> **Pluralsight Alignment:** *Python 3: Development Environments & Package Management* & *Python 3 Testing*  

---

## Why This Week Matters for Agentic AI

Before handing control to an LLM (like Claude on AWS Bedrock), we must build **engineering safety nets**:
1. **Isolated Virtual Environments (`venv`):** Prevent dependency conflicts across projects.
2. **Secret Management (`.env`):** Keep API keys (`ANTHROPIC_API_KEY`, AWS credentials) out of source code and GitHub (`SEC`).
3. **Automated Testing (`pytest`):** Prove every deterministic agent tool works—including edge cases and error scenarios—*before* an AI agent calls it.

---

## Core Concepts Covered

### 1. Organizing Python Applications
- **Modules & Packages:** Splitting monolithic scripts into focused modules (`config.py`, `stock_alert.py`, `main.py`, `tests/`).
- **Separation of Concerns:** Keeping business logic independent from configuration loading and external API clients.

### 2. Virtual Environments & Dependencies
```bash
# Create and activate an isolated environment
python3 -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows

# Install pinned dependencies
pip install -r requirements.txt
```
- **`requirements.txt`:** Pins exact or compatible package versions (e.g., `python-dotenv`, `pytest`, `anthropic`) for reproducible builds.

### 3. Environment Variables & Secret Hygiene
- Store secrets in a local `.env` file (listed in `.gitignore` so it is **never** committed).
- Commit a safe `.env.example` template showing required variable names without real keys.
- Load variables cleanly in `config.py` using `python-dotenv` (`load_dotenv()` + `os.getenv()`).

### 4. Automated Testing with `pytest`
- **Arrange → Act → Assert (AAA) Pattern:**
  1. **Arrange:** Set up test inputs or mock data.
  2. **Act:** Call the function under test.
  3. **Assert:** Verify the return value or expected exception (`pytest.raises`).
- **Testing Agent Tools First:** Validate boundary conditions (zero stock, negative quantities, missing config keys) deterministically before connecting an LLM.

---

## Hands-On Code in This Repo
- **Modular `ecommart_notify` Project:** [`projects/seller-agent/ecommart_notify/`](../../projects/seller-agent/ecommart_notify/)
- **Practice Tracker:** [`assignments/week-06/README.md`](../../assignments/week-06/README.md)
