# Pluralsight Learning Channel & DTA Dashboard Alignment

> **Pluralsight Channel:** [Agentic AI in Software Development Academy | Oct - Mar Learning Channel](https://app.pluralsight.com/channels/details/ef7cfa5a-4fd4-41d7-99f4-44aada048e1f)  
> **DTA Learner Portal:** [Digital Training Academy Dashboard](https://dta.education.gov.ng/learners/dashboard)  
> **Channel Curator:** Emilie Jones  
> **Assigned DTA Mentor:** Ogiugo Mike  

---

## Overview

The course has a live class every Tuesday and self-paced Pluralsight modules. Our Tuesday tutor, **Mudit Khetan**, walks the cohort through the class material and shares resource links on Drive. The table below shows how I’ve matched the Pluralsight courses to the weekly topics and eComMART work.

---

## Assigned Courses & Curriculum Mapping

| Pluralsight / DTA Module | Aligned Academy Week(s) | Core Competencies Covered | eComMART Squad Application | Status |
| :--- | :---: | :--- | :--- | :---: |
| **Agile Transformation: Organizational Agility** | Week 1 | Agile mindset, iterative vs. Waterfall delivery, product-oriented teams, continuous feedback loops | Framing eComMART's AI transformation into Epics (`E1`–`E3`) and an MVP Sprint 1 backlog | Assigned / In Progress |
| **Serving in Agile Teams** | Week 2 | Scrum roles (`PO`, `SM`, `Developers`), Sprint ceremonies, slicing stories into tasks, WIP limits, shared ownership | Running Sprint 1 for Story 1.1 & Story 2.2, role-tagging tasks (`DEV`, `DATA`, `EVAL`, `QA`, `UX`, `SEC`), and PR code reviews | In Progress (~31.5%) |
| **Python 3: The Big Picture** | Week 3 | Python's ecosystem, philosophy, use cases in automation, data processing, and AI application backends | Understanding how Python glue code connects data layers (`ProductCatalog`) with LLM tool calls | Assigned |
| **Python 3 Fundamentals** | Weeks 3 – 6 | Data types, collections (`dict`, `list`), control flow, functions, OOP classes, file I/O, and unit testing | Building `check_stock()`, `counter_offer()`, BANT lead scoring, `ProductCatalog`, and SQLite persistence | Assigned |
| **AWS Certified Cloud Practitioner: Cloud Foundations and Compute** | Week 7 | Cloud concepts, AWS global infrastructure, core compute, storage, and networking | Understanding AWS foundations for hosting eComMART services | Study guide in repo |
| **AWS Certified Cloud Practitioner: Deployment, Migration, and AI** | Week 8 | Deployment tools, migration services, analytics, AI services, security, and governance | Mapping AWS services to future eComMART deployment and AI milestones | Study guide in repo |
| **AWS Certified Cloud Practitioner: Monitoring, Security, and Pricing** | Week 9 | Monitoring and logging, account security, governance, cost management, billing, and support | Applying AWS observability, identity, security, and cost concepts to the eComMART target architecture | Study guide in progress |
| **AWS Bedrock & Claude Agent Development** *(Upcoming Additions)* | Weeks 11 – 24 | Foundation models on AWS Bedrock, Claude prompting, tool use, RAG knowledge bases, and multi-agent guardrails | Connecting the **Seller Agent** and **Buyer Agent** to Claude on AWS Bedrock with deterministic guardrails | Upcoming |

---

## Weekly Study Cadence

This is the weekly rhythm I’m following:

1. **Before Tuesday Live Class:**
   - Complete the assigned Pluralsight video modules for the week.
   - Log key takeaways in [`notes/pluralsight/`](../notes/pluralsight/README.md).
2. **During Tuesday Live Class:**
   - Capture live demo notes and breakout room solutions in [`notes/tuesday-sessions/`](../notes/tuesday-sessions/README.md).
   - Start the weekly Takeaway Hands-on Exercise during the final 15 minutes of class.
3. **After Tuesday Live Class (Wednesday – Monday):**
   - Complete and commit the weekly assignment inside [`assignments/`](../assignments/).
   - Practice the code examples inside [`labs/`](../labs/) and [`projects/`](../projects/) using a feature branch and Pull Request workflow.
