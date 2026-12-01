import json
import os

DB_DIR = "data"
DB_FILE = os.path.join(DB_DIR, "library_db.json")

DEFAULT_BOOKS = [
    {
        "id": "BK-001",
        "title": "Clean Architecture",
        "author": "Robert C. Martin",
        "category": "Software Engineering",
        "year": 2017,
        "stock": 5,
        "description": "A craftsman's guide to software structure and design."
    },
    {
        "id": "BK-002",
        "title": "Designing Data-Intensive Applications",
        "author": "Martin Kleppmann",
        "category": "Data Engineering",
        "year": 2017,
        "stock": 3,
        "description": "The big ideas behind reliable, scalable, and maintainable systems."
    },
    {
        "id": "BK-003",
        "title": "Enterprise Architecture as Strategy",
        "author": "Jeanne W. Ross",
        "category": "Information Systems",
        "year": 2006,
        "stock": 4,
        "description": "Creating a foundation for business execution."
    },
    {
        "id": "BK-004",
        "title": "Artificial Intelligence: A Modern Approach",
        "author": "Stuart Russell & Peter Norvig",
        "category": "Artificial Intelligence",
        "year": 2020,
        "stock": 2,
        "description": "Comprehensive introduction to the theory and practice of AI."
    }
]


def load_database() -> dict:
    if not os.path.exists(DB_DIR):
        os.makedirs(DB_DIR)

    if not os.path.exists(DB_FILE):
        initial_data = {
            "books": DEFAULT_BOOKS,
            "user_data": {
                "history": [],
                "favorites": [],
                "bookmarks": {}
            }
        }
        save_database(initial_data)
        return initial_data

    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {"books": DEFAULT_BOOKS, "user_data": {"history": [], "favorites": [], "bookmarks": {}}}


def save_database(data: dict) -> None:
    if not os.path.exists(DB_DIR):
        os.makedirs(DB_DIR)
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
