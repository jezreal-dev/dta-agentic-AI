# Week 3: Python 3 Foundations — Giving the AI "Hands"

> **Phase 1 — Building the Engine**  
> **Official Courseware:** [Week 3–6 Python Fundamentals Drive](https://drive.google.com/drive/folders/1UbHs_5Bv4EknTtKenINPyHCuyilTwhMn) · [Instructor Repo (`mudit-khetan/eComMART/week3`)](https://github.com/mudit-khetan/eComMART)  
> **Pluralsight Alignment:** *Python 3: The Big Picture* & *Python 3 Fundamentals*  

---

## Why This Week Matters for Agentic AI

An AI model (LLM) is just a brain—it cannot check inventory, compute discounts, or validate an order on its own. In Week 3, we build the deterministic Python functions ("hands") that accept inputs, handle bad data safely, and return structured **Dictionaries** (which map directly to JSON for LLM tool calling).

---

## Core Concepts Covered

### 1. Variables, Literals & Data Types
- **Strings:** Single quotes (`'SKU-100'`), double quotes (`"Buyer's Quote"`), triple quotes (`"""Multi-line"""`), and **f-strings** (`f"Total: {amount:.2f}"`).
- **Numbers & Booleans:** `int`, `float`, `bool` (`True`/`False`), `None`, and `math.isnan()` for missing numeric values.
- **Type Conversion:** Explicit casting (`int()`, `float()`, `str()`) inside safe wrappers rather than assuming user input is clean.

### 2. Collections (Data Layer Foundations)
| Collection | Syntax | Key Properties | eComMART Use Case |
| :--- | :--- | :--- | :--- |
| **List** | `["WM-4021", "UH-1102"]` | Ordered, mutable | Shopping cart line items & SKU lists |
| **Tuple** | `("Mumbai", "Same-day")` | Ordered, immutable | Fixed delivery zone mappings & `(sku, qty)` pairs |
| **Dictionary** | `{"sku": "WM-4021", "stock": 120}` | Key-value pairs, fast lookup | Product catalog records & structured Agent Tool I/O |
| **Set** | `{"Electronics", "Wearables"}` | Unordered, unique items | Deduplicating categories & set operations (`union`, `intersection`) |

### 3. Control Flow & Comprehensions
- **Conditionals (`if / elif / else`):** Implementing tiered business rules (e.g., membership tiers and cart discount thresholds).
- **Loops (`for`, `while`, `range()`):** Iterating over cart items, skipping invalid entries with `continue`, and building interactive CLI menus.
- **List Comprehensions:** Concise filtering and transformation:
  ```python
  in_stock_names = [p["name"] for p in products if p["stock"] > 0]
  ```

### 4. Functions, Scope & Exceptions
- **Pure Functions & Docstrings:** Single-responsibility functions with clear `Args` and `Returns` docstrings so future AI agents understand how to call them.
- **Flexible Arguments:** Default parameters, `*args`, and `**kwargs`.
- **LEGB Scope Rule:** `Local → Enclosing → Global → Built-in`.
- **Defensive Input Validation (`try / except / finally`):**
  - `is_nan(value)` catches `None`, empty strings, and `NaN`.
  - `safe_eval_price(raw)` safely parses numeric strings without crashing the agent.

---

## Hands-On Code in This Repo
- **Live Session Demos:** [`labs/week-03-python-fundamentals/cohort-1-demo/`](../../labs/week-03-python-fundamentals/cohort-1-demo/) (`001.py`–`004.py`)
- **eComMART Mini Agent Tool:** [`projects/seller-agent/mini_agent_tool.py`](../../projects/seller-agent/mini_agent_tool.py)
- **Exercise Tracker:** [`assignments/week-03/README.md`](../../assignments/week-03/README.md)
