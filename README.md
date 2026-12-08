# Inventory & Stock Management System (Python + MySQL)

A two-layer console-based **Inventory & Stock Management System** built with **Python** and **MySQL**. Python handles CLI interaction, input validation, business rules, and object modeling, while MySQL manages relational storage, referential integrity, atomic transactions, and analytical reporting.

---

## Project Architecture

```text
inventory_management_system/
├── models.py     # Domain classes (Product, Sale) & custom exceptions
├── database.py   # MySQL connection, DDL table creation, atomic purchase/sale transactions
├── reports.py    # Analytical SQL queries (CASE, INNER JOIN, GROUP BY, RANK() OVER)
└── main.py       # Interactive CLI menu loop (match-case) & error handling