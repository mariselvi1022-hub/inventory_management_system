# Inventory Management System

A Python command-line application backed by MySQL for managing product catalogs, tracking real-time stock levels, and monitoring low-stock thresholds using Object-Oriented Programming (OOP).

## Features

- **Product & Supplier CRUD:** Add, view, update, and remove products and supplier records.
- **Stock Level Tracking:** Record incoming restocks and outgoing stock movements with audit logging.
- **Low-Stock Threshold Monitoring:** Automatically flags items falling below minimum stock levels for timely replenishment.
- **Database Integrity & Security:** Uses parameterized SQL queries to prevent SQL injection, explicit transaction management (`commit`/`rollback`), and exception handling.

## Tech Stack

- **Language:** Python 3.10+
- **Database:** MySQL 8.0
- **Database Connector:** `mysql-connector-python`
- **Design:** Object-Oriented Programming (OOP)

## Project Structure

```text
inventorysystem/
│
├── main.py          # CLI menu and user interaction workflows
├── models.py        # OOP classes and business logic for products/suppliers
├── database.py      # MySQL connection setup, table initialization, and SQL helpers
├── reports.py       # Low-stock alerts and inventory summary reports
├── README.md
└── .gitignore