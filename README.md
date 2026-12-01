# LibraCore CLI — Bilingual Online Library Management System

A modular, zero-dependency command-line library management system built with Python 3. Designed with a clean separation between storage persistence, business logic, automated unit testing, and a bilingual terminal interface (English & Indonesian).

## Key Features
- **Instant Bilingual Switcher (`EN` / `ID`):** Dynamically toggles the entire user interface, prompts, and validation messages between English and Indonesian at runtime.
- **Role-Based Access Control:**
  - **Admin Dashboard:** Full CRUD operations (Create, Read, Update, Delete) with PIN authentication (`admin123`), stock management, and CSV catalog reporting.
  - **Reader Portal:** Catalog browsing, multi-field search (ID, Title, Author), category filtering, checkout/reading history logging, favorites toggling, page-level bookmarking with notes, and CSV reading history export.
- **CSV Reporting Exports:** Generates timestamped `.csv` reports for both full book catalogs and user reading histories inside `exports/`.
- **Persistent JSON Storage:** Automatically initializes and synchronizes catalog and user activity data to `data/library_db.json`.
- **Robust Exception Handling & Unit Testing:** Custom domain exceptions (`LibraryException`) and comprehensive `unittest` coverage verifying CRUD operations, search/filter logic, user collections, and CSV exports.

## Project Structure
```text
libracore-cli/
├── main.py                  # CLI presentation layer & bilingual localization dictionary
├── library_engine.py        # Core business logic, CRUD, search/filter, CSV exports, & exceptions
├── storage.py               # JSON file I/O and default catalog seeding
├── test_library_engine.py   # Automated unit test suite using Python's unittest
├── data/
│   └── library_db.json      # Auto-generated persistent storage (git-ignored)
└── exports/
    └── *.csv                # Auto-generated CSV reports (git-ignored)
```

## Quick Start (Ubuntu / Linux)
1. **Clone the repository:**
   ```bash
   git clone https://github.com/azkafazapranajaya2007-cell/libracore-cli.git
   cd libracore-cli
   ```
2. **Run the application** (requires Python 3.8+):
   ```bash
   python3 main.py
   ```
3. **Run the automated unit tests:**
   ```bash
   python3 -m unittest discover -v
   ```

## Sample Terminal Output
```text
==================================================================================
  LIBRACORE CLI — ONLINE LIBRARY MANAGEMENT SYSTEM
  Language: ENGLISH [EN]
  >> USER PORTAL — DIGITAL LIBRARY
==================================================================================

ID       | TITLE                          | AUTHOR               | CATEGORY               | YEAR   | STOCK
---------------------------------------------------------------------------------------------------------
BK-001   | Clean Architecture             | Robert C. Martin     | Software Engineering   | 2017   | 5    
BK-002   | Designing Data-Intensive Ap... | Martin Kleppmann     | Data Engineering       | 2017   | 3    
BK-003   | Enterprise Architecture as ... | Jeanne W. Ross       | Information Systems    | 2006   | 4    
BK-004   | Artificial Intelligence: A ... | Stuart Russell & ... | Artificial Intelligence| 2020   | 2    
---------------------------------------------------------------------------------------------------------
```
