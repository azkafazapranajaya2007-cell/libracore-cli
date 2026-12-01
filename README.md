# LibraCore CLI — Bilingual Online Library Management System

A modular, zero-dependency command-line library management system built with Python 3. Designed with a clean separation between storage persistence, business logic, and a bilingual terminal interface (English & Indonesian).

## Key Features
- **Instant Bilingual Switcher (`EN` / `ID`):** Dynamically toggles the entire user interface, prompts, and validation messages between English and Indonesian at runtime.
- **Role-Based Access Control:**
  - **Admin Dashboard:** Full CRUD operations (Create, Read, Update, Delete) with PIN authentication (`admin123`) and stock management.
  - **Reader Portal:** Catalog browsing, multi-field search (ID, Title, Author), category filtering, checkout/reading history logging, favorites toggling, and page-level bookmarking with notes.
- **Persistent JSON Storage:** Automatically initializes and synchronizes catalog and user activity data to `data/library_db.json`.
- **Robust Exception Handling:** Custom domain exceptions (`LibraryException`) and input validation to gracefully handle non-numeric inputs, missing IDs, out-of-stock items, and invalid page numbers.

## Project Structure
```text
libracore-cli/
├── main.py              # CLI presentation layer & bilingual localization dictionary
├── library_engine.py    # Core business logic, CRUD, search/filter algorithms, & exceptions
├── storage.py           # JSON file I/O and default catalog seeding
└── data/
    └── library_db.json  # Auto-generated persistent storage
