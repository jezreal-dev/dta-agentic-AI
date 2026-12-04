<div align="center">

# DTA Agentic AI Learning Portfolio

**I’m working through DTA’s Agentic AI program and using this repo to keep my notes, exercises, and project code together.**

[![DTA Program](https://img.shields.io/badge/DTA-Agentic%20AI-1769AA?style=flat-square)](https://dta.education.gov.ng/learners/dashboard)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![AWS](https://img.shields.io/badge/AWS-CLF--C02%20%7C%20Bedrock-232F3E?style=flat-square&logo=amazon-aws&logoColor=white)](https://aws.amazon.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

[Roadmap](#24-week-curriculum-roadmap) · [eComMART](#ecommart-current-work-and-next-steps) · [Repository](#explore-the-repository) · [Quick Start](#quick-start) · [Resources](#official-academy-resources)

</div>

---

## About This Repo

I’m Jezreal Momoh, working through the **Digital Training Academy (DTA) — Agentic AI in Software Development** program. I use this repo to keep my study notes, assignments, practice labs, and eComMART project together. The coursework covers Agile, Python, databases, Linux, AWS, and agentic AI.

The notes are in my own words, with links to official docs and course resources. I keep original course files and transcripts in `local-reference/`; `.gitignore` keeps them out of this public repo.

Our cohort meets on Tuesdays with tutor **Mudit Khetan**, who walks us through the classes and shares the Drive resources. My assigned mentor is **Ogiugo Mike**. The program is sponsored by Nigeria’s **FME / NESRI** initiative, and our Pluralsight channel is curated by **Emilie Jones**.

---

## eComMART: Current Work and Next Steps

The course uses eComMART as a running example. Buyers need quotes; suppliers need help checking stock and sorting incoming leads. Here’s the goal and what I have in the repo so far.

```mermaid
flowchart LR
    subgraph CURRENT[In the repo now]
        TOOLS[Seller-side Python tools]
        CATALOG[(SQLite product catalog)]
        ALERTS[Low-stock notifier]
    end

    subgraph LATER[Planned course work]
        BUYER[Buyer] --> AGENT[Buyer Agent]
        AGENT --> BEDROCK[AWS Bedrock<br/>multi-agent workflow]
    end

    TOOLS -. planned integration .-> BEDROCK

    classDef current fill:#edf5f0,color:#244334,stroke:#628a70
    classDef planned fill:#f5f6f8,color:#455468,stroke:#8b99a8,stroke-dasharray:5 5
    class BUYER,AGENT,BEDROCK planned
    class TOOLS,CATALOG,ALERTS current
```

The green nodes are code in this repo; dashed nodes are planned. The tools, catalog, and notifier are separate pieces today—there isn’t an end-to-end AI agent running yet.

---

## 24-Week Curriculum Roadmap

> **Why start with the basics?** The agent work comes later in the course. First, I’m learning to write the Python tools, store data, and test the rules those agents will rely on.

### Phase 1: Building the Engine (Weeks 1 – 6)

| Week | Topic | Study Guide | Deliverables & Code |
| :---: | :--- | :--- | :--- |
| **01** | **Agile Fundamentals & Welcome to the Team** | [Study Guide](docs/week-01-agile-fundamentals/README.md) · [Slides Summary](docs/week-01-agile-fundamentals/slides-summary.md) | [5 SMART User Stories & NFRs](assignments/week-01/README.md) |
| **02** | **Serving in Agile Teams & Collaboration** | [Team Guide](docs/week-02-agile-teams/README.md) · [Git & PR Workflow](docs/week-02-agile-teams/git-vscode-guide.md) | [Story 2.1 Mini Sprint Plan](assignments/week-02/submission.md) · [`counter_offer.py`](projects/seller-agent/counter_offer.py) |
| **03** | **Python 3 Foundations** | [Python Foundations](docs/week-03-python-fundamentals/README.md) | [Week 3 Exercises](assignments/week-03/README.md) · [`mini_agent_tool.py`](projects/seller-agent/mini_agent_tool.py) |
| **04** | **Python OOP & File Handling** | [OOP & Files Guide](docs/week-04-oop-and-file-handling/README.md) | [Week 4 Exercises](assignments/week-04/README.md) · [`ls_dir.py`](labs/week-04-oop-and-file-handling/ls_dir.py) |
| **05** | **Databases & Best Practices** | [SQLite & Best Practices](docs/week-05-databases-and-best-practices/README.md) | [SQLite Practice](assignments/week-05/README.md) · [`catalog_db.py`](projects/seller-agent/catalog_db.py) |
| **06** | **Testing & Environments** | [Environments & Testing](docs/week-06-environments-and-testing/README.md) | [Week 6 Challenges](assignments/week-06/README.md) · [`ecommart_notify/`](projects/seller-agent/ecommart_notify/) |

### Phase 2: Linux & AWS Cloud Practitioner `CLF-C02` (Weeks 7 – 10)

| Week | Topic | Study Guide | Hands-on & Progress |
| :---: | :--- | :--- | :--- |
| **07** | **Linux CLI & AWS Cloud Introduction** | [Linux & AWS Intro](docs/week-07-linux-and-aws-foundations/README.md) | [`http.restbook`](labs/week-07-linux-and-apis/http.restbook) · Complete |
| **08** | **AWS Security, Governance & AI Services** | [Security & Governance](docs/week-08-aws-deployment-and-security/README.md) | Completed |
| **09** | **AWS Monitoring, Security & Pricing (`CLF-C02`)** | [Monitoring, Security & Pricing](docs/week-09-aws-compute-storage-networking/README.md) | Study guide in progress |
| **10** | **AWS Cloud Practitioner Review & Readiness** | [Full 24-Week Roadmap](curriculum/roadmap-24-weeks.md) | *Upcoming* |

### Phases 3 – 4: LLMs, AWS Bedrock & Claude Multi-Agent Systems (Weeks 11 – 24)
* **Weeks 11–18:** Prompt Engineering, Tool Calling, Evaluation Harnesses (`EVAL`), AWS Bedrock Foundations, and Knowledge Bases (RAG).
* **Weeks 19–24:** Multi-Agent Orchestration (Buyer Agent ↔ Seller Agent), Guardrails, Observability, and Capstone Demo.

---

## Explore the Repository

**Learn**
- [`curriculum/`](curriculum/) — the 24-week roadmap, course alignment, and resource links.
- [`docs/`](docs/) — my original study guides for Weeks 1–9.

**Practice**
- [`assignments/`](assignments/) — exercises and submissions from Weeks 1–6.
- [`labs/`](labs/) — coding practice and live-session demos.

**Build**
- [`projects/README.md`](projects/README.md) — overview of the eComMART project.
- [`projects/seller-agent/`](projects/seller-agent/) — negotiation, order, catalog, and low-stock tools.
- [`projects/shared/`](projects/shared/) — shared sample catalog data.
- [`projects/buyer-agent/`](projects/buyer-agent/) — reserved for the Buyer Agent, which is planned work.

**Review**
- [`notes/pluralsight/`](notes/pluralsight/) — course notes grouped by week.
- [`notes/tuesday-sessions/`](notes/tuesday-sessions/) — notes from our cohort classes.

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
cd projects/seller-agent/ecommart_notify
python3 -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Run the low-stock notifier and unit tests
python3 main.py
python3 -m pytest -v
```

---

## What I’m Practicing

I’m learning to keep changes small, connect each acceptance criterion to work and a way to check it, and turn failures into test cases. For requests outside the rules, the system should leave the decision to a person.

---

## Official Academy Resources

* **Master Resource Index:** [Maximus Academy Resources](https://docs.google.com/document/d/1hWpe1vlRdq4M08aTkKT2W97X-5aU32LhKLkiDbafA3o/edit?usp=drivesdk)
* **Instructor Reference Repo:** [mudit-khetan/eComMART](https://github.com/mudit-khetan/eComMART)
* **Weeks 3–6 Python Drive:** [Google Drive Folder](https://drive.google.com/drive/folders/1UbHs_5Bv4EknTtKenINPyHCuyilTwhMn)
* **Full Links Directory:** [`curriculum/shared-resources.md`](curriculum/shared-resources.md)
