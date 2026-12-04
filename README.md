<div align="center">

# Agentic AI in Software Development — Learning Monorepo

**A 24-week hands-on engineering journey building the `eComMART` Multi-Agent Commerce System—from Agile & Python foundations to AWS Bedrock and Claude Agents.**

[![Program](https://img.shields.io/badge/DTA-Agentic%20AI%20(Advanced)-0A66C2?style=for-the-badge)](https://dta.education.gov.ng/learners/dashboard)
[![Initiative](https://img.shields.io/badge/FME%20%7C%20NESRI-Nigeria-008751?style=for-the-badge)](https://dta.education.gov.ng)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![AWS](https://img.shields.io/badge/AWS-CLF--C02%20%7C%20Bedrock-232F3E?style=for-the-badge&logo=amazon-aws&logoColor=white)](https://aws.amazon.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

[Curriculum Roadmap](#-24-week-curriculum-roadmap) • [Architecture](#-ecommart-system-architecture) • [Quick Start](#-quick-start) • [Official Resources](#-official-academy-resources)

</div>

---

## About This Repository

This repository is my personal study hub, documentation archive, and engineering codebase for the **Digital Training Academy (DTA) — Agentic AI in Software Development** track (Oct – Mar). It is structured so that anyone following the curriculum—even as a beginner—can trace how deterministic software engineering practices (**Agile, Git, Python, OOP, SQLite, `pytest`, Linux, and AWS**) build up to production-grade **Agentic AI**.

* **Learner:** Jezreal Momoh
* **Assigned Mentor:** Ogiugo Mike
* **Sponsoring Body:** Federal Ministry of Education (FME) — Nigeria Education Sector Renewal Initiative (NESRI)
* **Learning Platforms:** DTA Portal · Pluralsight Learning Channel (Curated by Emilie Jones)

---

## The `eComMART` System Architecture

Throughout the 24-week program, we act as engineers on the **eComMART AI Squad**, solving two core bottlenecks in a growing B2B marketplace: slow buyer quote turnaround and manual supplier lead qualification.

```mermaid
flowchart LR
    Buyer(["Buyer"]) --> BuyerAgent["Buyer Agent\n(Procurement Assistant)\n• 1-Step RFQ Submission\n• Real-Time RFQ Tracking"]
    BuyerAgent <-->|"RFQ & Negotiation"| SellerAgent["Seller Agent\n(Storefront Assistant)\n• Live Stock Check\n• BANT Lead Scoring\n• Floor-Safe Counter-Offers"]
    SellerAgent -->|"Human-in-the-Loop\nEscalation (FR-05)"| Supplier(["Supplier"])
    SellerAgent -->|"Parameterized CRUD"| DB[("SQLite Memory\nProductCatalog & Audit Log")]
```

---

## 24-Week Curriculum Roadmap

> **Why build the engine first (Weeks 1–6)?**  
> An LLM is just a brain. Without deterministic Python tools ("hands"), persistent databases ("memory"), and automated tests ("safety nets"), an autonomous agent will hallucinate stock, leak secrets, or violate pricing rules.

### Phase 1: Building the Engine (Weeks 1 – 6)

| Week | Topic | Study Guide | Deliverables & Code |
| :---: | :--- | :--- | :--- |
| **01** | **Agile Fundamentals & Welcome to the Team** | [Study Guide](docs/week-01-agile-fundamentals/README.md) · [Slides Summary](docs/week-01-agile-fundamentals/slides-summary.md) | [5 SMART User Stories & NFRs](assignments/week-01/README.md) |
| **02** | **Serving in Agile Teams & Collaboration** | [Team Guide](docs/week-02-agile-teams/README.md) · [Git & PR Workflow](docs/week-02-agile-teams/git-vscode-guide.md) | [Story 2.1 Mini Sprint Plan](assignments/week-02/submission.md) · [`counter_offer.py`](projects/seller-agent/counter_offer.py) |
| **03** | **Python 3 Foundations — Giving the AI "Hands"** | [Python Foundations](docs/week-03-python-fundamentals/README.md) | [Week 3 Exercises](assignments/week-03/README.md) · [`mini_agent_tool.py`](projects/seller-agent/mini_agent_tool.py) |
| **04** | **Python OOP & File Handling** | [OOP & Files Guide](docs/week-04-oop-and-file-handling/README.md) | [Week 4 Exercises](assignments/week-04/README.md) · [`ls_dir.py`](labs/week-04-oop-and-file-handling/ls_dir.py) |
| **05** | **Databases & Best Practices — Giving the AI "Memory"** | [SQLite & Best Practices](docs/week-05-databases-and-best-practices/README.md) | [SQLite Practice](assignments/week-05/README.md) · [`catalog_db.py`](projects/seller-agent/catalog_db.py) |
| **06** | **Pro Code — Environments, `.env` & `pytest`** | [Environments & Testing](docs/week-06-environments-and-testing/README.md) | [Week 6 Challenges](assignments/week-06/README.md) · [`ecommart_notify/`](projects/seller-agent/ecommart_notify/) |

### Phase 2: Linux & AWS Cloud Practitioner `CLF-C02` (Weeks 7 – 10)

| Week | Topic | Study Guide | Labs & Status |
| :---: | :--- | :--- | :--- |
| **07** | **Linux CLI & AWS Cloud Introduction** | [Linux & AWS Intro](docs/week-07-linux-and-aws-foundations/README.md) | [`http.restbook`](labs/week-07-linux-and-apis/http.restbook) |
| **08** | **AWS Security, Governance & AI Services** | [Security & Governance](docs/week-08-aws-deployment-and-security/README.md) | *In Progress* |
| **09** | **AWS Core Compute, Storage, Networking & Pricing** | [Compute, Storage & VPC](docs/week-09-aws-compute-storage-networking/README.md) | *Upcoming* |
| **10** | **AWS Cloud Practitioner Review & Readiness** | [Full 24-Week Roadmap](curriculum/roadmap-24-weeks.md) | *Upcoming* |

### Phases 3 – 4: LLMs, AWS Bedrock & Claude Multi-Agent Systems (Weeks 11 – 24)
* **Weeks 11–18:** Prompt Engineering, Tool Calling, Evaluation Harnesses (`EVAL`), AWS Bedrock Foundations, and Knowledge Bases (RAG).
* **Weeks 19–24:** Multi-Agent Orchestration (Buyer Agent ↔ Seller Agent), Guardrails, Observability, and Capstone Demo.

---

## Repository Structure

```text
dta-agentic-AI/
├── README.md                                 # Master overview, architecture & curriculum index
├── LICENSE                                   # MIT License
├── curriculum/                               # 24-week roadmap, Pluralsight alignment & official links
├── docs/                                     # Original, beginner-friendly Markdown study guides (Weeks 1–9)
├── assignments/                              # Weekly deliverables, Mini Sprint Plans & exercise trackers
├── projects/                                 # eComMART Agentic Commerce System codebase
│   ├── seller-agent/                         # counter_offer.py, mini_agent_tool.py, catalog_db.py, ecommart_notify/
│   ├── buyer-agent/                          # Buyer Agent procurement tools (Epic E3)
│   └── shared/                               # Shared schemas & sample_catalog.json
├── labs/                                     # Hands-on coding labs & live session scripts
└── notes/                                    # Pluralsight study index & Tuesday live session notes
```

---

## Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/jezreal-dev/dta-agentic-AI.git
cd dta-agentic-AI
```

### 2. Run Standalone eComMART Agent Tools (No Extra Dependencies)
```bash
# Week 2: Floor-price negotiation guardrail (Story 2.2)
python3 projects/seller-agent/counter_offer.py

# Week 3: Deterministic order, discount & delivery tool
python3 projects/seller-agent/mini_agent_tool.py
```

### 3. Run the Modular `ecommart_notify` App & `pytest` Suite (Week 6)
```bash
python3 -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
pip install -r projects/seller-agent/ecommart_notify/requirements.txt

# Run the low-stock notifier and unit tests
python3 projects/seller-agent/ecommart_notify/main.py
pytest projects/seller-agent/ecommart_notify/tests/ -v
```

---

## Core Engineering Standards

1. **Git Branching Discipline:** Never commit feature work directly to `main`. Use `branch → work → test → Pull Request → review → merge`.
2. **Acceptance Criteria Coverage:** Every Acceptance Criterion (`AC`) must have both a **build task** and a **proof task**.
3. **4 AI-Ready Habits:**
   * **Run Experiments:** Test changes against a hypothesis, metric, and time-box.
   * **Log Failure Cases:** Turn every hallucination or rule violation into a permanent regression test.
   * **Measurable Criteria:** Pair AI features with objective thresholds (e.g., *`< 5s` latency in 95% of 20 runs*, *`0/20` invented stock*).
   * **Human-in-the-Loop:** Enforce deterministic guardrails in code and escalate out-of-policy requests to humans.

---

## Official Academy Resources

* **Master Resource Index:** [Maximus Academy Resources](https://docs.google.com/document/d/1hWpe1vlRdq4M08aTkKT2W97X-5aU32LhKLkiDbafA3o/edit?usp=drivesdk)
* **Instructor Reference Repo:** [mudit-khetan/eComMART](https://github.com/mudit-khetan/eComMART)
* **Weeks 3–6 Python Drive:** [Google Drive Folder](https://drive.google.com/drive/folders/1UbHs_5Bv4EknTtKenINPyHCuyilTwhMn)
* **Full Links Directory:** [`curriculum/shared-resources.md`](curriculum/shared-resources.md)
