import csv
import os
from datetime import datetime
from storage import load_database, save_database

EXPORT_DIR = "exports"


class LibraryException(Exception):
    """Custom exception for domain-specific validation errors."""
    pass


class LibrarySystem:
    def __init__(self):
        self.db = load_database()
        self.books = self.db.get("books", [])
        self.user_data = self.db.get("user_data", {
            "history": [],
            "favorites": [],
            "bookmarks": {}
        })

    def _sync(self):
        self.db["books"] = self.books
        self.db["user_data"] = self.user_data
        save_database(self.db)

    def _generate_id(self) -> str:
        if not self.books:
            return "BK-001"
        max_num = max(int(b["id"].split("-")[1]) for b in self.books)
        return f"BK-{max_num + 1:03d}"

    # --- ADMIN: CRUD OPERATIONS ---
    def add_book(self, title: str, author: str, category: str, year: int, stock: int, description: str) -> dict:
        if not title.strip() or not author.strip() or not category.strip():
            raise LibraryException("EMPTY_FIELDS")
        if year < 1000 or year > datetime.now().year + 1:
            raise LibraryException("INVALID_YEAR")
        if stock < 0:
            raise LibraryException("NEGATIVE_STOCK")

        new_book = {
            "id": self._generate_id(),
            "title": title.strip(),
            "author": author.strip(),
            "category": category.strip(),
            "year": year,
            "stock": stock,
            "description": description.strip() or "-"
        }
        self.books.append(new_book)
        self._sync()
        return new_book

    def update_book(self, book_id: str, title: str, author: str, category: str, year: int, stock: int, description: str) -> dict:
        book = self.get_book_by_id(book_id)
        if not book:
            raise LibraryException("BOOK_NOT_FOUND")
        if year < 1000 or year > datetime.now().year + 1:
            raise LibraryException("INVALID_YEAR")
        if stock < 0:
            raise LibraryException("NEGATIVE_STOCK")

        if title.strip():
            book["title"] = title.strip()
        if author.strip():
            book["author"] = author.strip()
        if category.strip():
            book["category"] = category.strip()
        book["year"] = year
        book["stock"] = stock
        if description.strip():
            book["description"] = description.strip()

        self._sync()
        return book

    def delete_book(self, book_id: str) -> dict:
        book = self.get_book_by_id(book_id)
        if not book:
            raise LibraryException("BOOK_NOT_FOUND")

        self.books = [b for b in self.books if b["id"] != book["id"]]
        if book["id"] in self.user_data["favorites"]:
            self.user_data["favorites"].remove(book["id"])
        self.user_data["bookmarks"].pop(book["id"], None)

        self._sync()
        return book

    # --- SHARED: READ, SEARCH & FILTER ---
    def get_all_books(self) -> list:
        return self.books

    def get_book_by_id(self, book_id: str):
        target = book_id.strip().upper()
        for book in self.books:
            if book["id"] == target:
                return book
        return None

    def search_books(self, keyword: str) -> list:
        kw = keyword.strip().lower()
        if not kw:
            return self.books
        return [
            b for b in self.books
            if kw in b["title"].lower() or kw in b["author"].lower() or kw in b["id"].lower()
        ]

    def get_categories(self) -> list:
        return sorted(list({b["category"] for b in self.books}))

    def filter_by_category(self, category: str) -> list:
        cat = category.strip().lower()
        return [b for b in self.books if b["category"].lower() == cat]

    # --- USER: BORROW/READ, HISTORY, FAVORITES, BOOKMARKS ---
    def borrow_or_read_book(self, book_id: str) -> dict:
        book = self.get_book_by_id(book_id)
        if not book:
            raise LibraryException("BOOK_NOT_FOUND")
        if book["stock"] <= 0:
            raise LibraryException("OUT_OF_STOCK")

        book["stock"] -= 1
        record = {
            "book_id": book["id"],
            "title": book["title"],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.user_data["history"].insert(0, record)
        self._sync()
        return book

    def toggle_favorite(self, book_id: str) -> bool:
        book = self.get_book_by_id(book_id)
        if not book:
            raise LibraryException("BOOK_NOT_FOUND")

        favs = self.user_data["favorites"]
        if book["id"] in favs:
            favs.remove(book["id"])
            added = False
        else:
            favs.append(book["id"])
            added = True

        self._sync()
        return added

    def set_bookmark(self, book_id: str, page: int, note: str) -> dict:
        book = self.get_book_by_id(book_id)
        if not book:
            raise LibraryException("BOOK_NOT_FOUND")
        if page <= 0:
            raise LibraryException("INVALID_PAGE")

        bookmark_entry = {
            "book_id": book["id"],
            "title": book["title"],
            "page": page,
            "note": note.strip() or "-",
            "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.user_data["bookmarks"][book["id"]] = bookmark_entry
        self._sync()
        return bookmark_entry

    def get_favorites_list(self) -> list:
        fav_ids = set(self.user_data["favorites"])
        return [b for b in self.books if b["id"] in fav_ids]

    def get_bookmarks_list(self) -> list:
        return list(self.user_data["bookmarks"].values())

    def get_history_list(self) -> list:
        return self.user_data["history"]

    # --- REPORTING: CSV EXPORTS ---
    def export_catalog_csv(self, output_dir: str = EXPORT_DIR) -> str:
        os.makedirs(output_dir, exist_ok=True)
        filename = f"catalog_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        filepath = os.path.join(output_dir, filename)

        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=["id", "title", "author", "category", "year", "stock", "description"]
            )
            writer.writeheader()
            writer.writerows(self.books)
        return filepath

    def export_history_csv(self, output_dir: str = EXPORT_DIR) -> str:
        if not self.user_data["history"]:
            raise LibraryException("NO_HISTORY_TO_EXPORT")

        os.makedirs(output_dir, exist_ok=True)
        filename = f"reading_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        filepath = os.path.join(output_dir, filename)

        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["book_id", "title", "timestamp"])
            writer.writeheader()
            writer.writerows(self.user_data["history"])
        return filepath
