# Week 5: Databases & Best Practices — Giving the AI "Memory"

> **Phase 1 — Building the Engine**  
> **Official Courseware:** [`mudit-khetan/eComMART/Week 5`](https://github.com/mudit-khetan/eComMART/tree/main/Week%205)  
> **Pluralsight Alignment:** *Python Relational Database Integration*, *Working with Databases in Python 3* & *Python 3 Best Practices*  

---

## Why This Week Matters for Agentic AI

Flat JSON and CSV files do not scale—concurrent writes corrupt data, and lookups require loading entire files into memory. **An AI agent without a database has amnesia.** By moving `eComMART` to **SQLite**, our Seller and Buyer agents gain persistent, queryable long-term memory for inventory, orders, and audit logs (`NFR-06`).

---

## Core Concepts Covered

### 1. Relational Database Fundamentals
- **Tables, Rows & Columns:** Structured schemas with data types (`INTEGER`, `TEXT`, `REAL`).
- **Primary Keys (`PRIMARY KEY`) & Foreign Keys:** Uniquely identifying every product (`sku` / `id`) and linking orders to products.

### 2. Essential SQL (`CRUD`)
| Operation | SQL Statement | eComMART Example |
| :--- | :--- | :--- |
| **Create** | `INSERT INTO products (...) VALUES (...)` | Add a new supplier SKU to the catalog |
| **Read** | `SELECT ... FROM products WHERE ...` | Check live stock and floor price before quoting |
| **Update** | `UPDATE products SET stock = ? WHERE sku = ?` | Decrement stock after an order is confirmed |
| **Delete** | `DELETE FROM products WHERE sku = ?` | Remove a discontinued item |

### 3. Python `sqlite3` Integration & Security
- **Connection & Cursor Flow:** `conn = sqlite3.connect("ecommart.db")` → `cursor = conn.cursor()` → `execute()` → `fetchall()` / `fetchone()`.
- **Parameterized Queries (`?` placeholders):** **Never** concatenate user or LLM input directly into SQL strings (`f"SELECT ... {sku}"`); always use parameterized queries to prevent **SQL injection**.
- **Transactions (`commit()` & `rollback()`):** Ensuring multi-step inventory updates succeed or fail atomically.

### 4. Python Best Practices
- **PEP 8 Style Guidelines:** Consistent naming (`snake_case` functions, `PascalCase` classes), 4-space indentation, clean imports.
- **Type Checking & Docstrings:** Adding type hints (`def get_stock(sku: str) -> int:`) so tools and teammates catch bugs early.
- **Three-Layer Architecture:** Separating CLI/Agent presentation, business logic, and database persistence.

---

## Hands-On Code in This Repo
- **Seller Agent SQLite Catalog:** [`projects/seller-agent/catalog_db.py`](../../projects/seller-agent/catalog_db.py)
- **eComMART SQLite Examples:** [`labs/week-05-databases-and-best-practices/ecommart-sqlite-examples/`](../../labs/week-05-databases-and-best-practices/ecommart-sqlite-examples/)
- **Practice Tracker:** [`assignments/week-05/README.md`](../../assignments/week-05/README.md)
