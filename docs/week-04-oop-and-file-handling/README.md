# Week 4: Python OOP & File Handling — Organizing the Engine

> **Phase 1 — Building the Engine**  
> **Official Courseware:** [`mudit-khetan/eComMART/Week 4`](https://github.com/mudit-khetan/eComMART/tree/main/Week%204)  
> **Pluralsight Alignment:** *Classes and Object-Oriented Programming in Python 3* & *Working with Files in Python 3*  

---

## Why This Week Matters for Agentic AI

As an application grows, loose functions and global dictionaries turn into fragile "spaghetti code." Modern AI frameworks (like LangChain, CrewAI, and AWS Bedrock Agents) are built around **Object-Oriented Programming (OOP)**—where agents, tools, and catalogs are classes with clear state and methods. Meanwhile, **File Handling** lets your tools persist data and load configuration from JSON and CSV files.

---

## Core Concepts Covered

### 1. Classes, Objects & `__init__`
- **Class vs. Object:** A class (`Product`) is the blueprint; an object (`pump = Product(...)`) is a concrete instance.
- **`__init__` and `self`:** Initializing instance attributes cleanly when an object is created.
- **String Representations:** `__str__` (human-readable display) vs. `__repr__` (developer debugging).

### 2. Encapsulation, Inheritance & Composition
- **Encapsulation & `@property`:** Protecting internal state (e.g., preventing a product's `floor_price` or `stock` from being set to a negative number via setter validation).
- **Inheritance (`super()`):** Extending a base class (e.g., `PhysicalProduct(Product)` vs. `DigitalProduct(Product)`).
- **Composition (*"has-a"* over *"is-a"*):** A `ProductCatalog` *contains* a collection of `Product` objects rather than inheriting from `list`.
- **Dataclasses & Slots:** Reducing boilerplate with `@dataclass` and optimizing memory with `__slots__`.

### 3. Safe File Handling & Configuration
- **Context Managers (`with open(...)`):** Automatically closes file handles even if an exception occurs (`"r"`, `"w"`, `"a"` modes).
- **Structured Formats:**
  - `csv` module (`DictReader`, `DictWriter`) for tabular supplier exports.
  - `json` module (`json.load`, `json.dump`) for structured catalogs and app configuration.
- **Directory & Path Management:** Using `os.path`, `pathlib.Path.glob()`, `fnmatch`, and `zipfile` to discover, organize, and archive files safely.
- **File Error Handling:** Catching `FileNotFoundError`, `PermissionError`, and `json.JSONDecodeError`.

---

## Hands-On Code in This Repo
- **File & Archive Practice (`ls_dir.py`):** [`labs/week-04-oop-and-file-handling/ls_dir.py`](../../labs/week-04-oop-and-file-handling/ls_dir.py)
- **Exercise Tracker:** [`assignments/week-04/README.md`](../../assignments/week-04/README.md)
