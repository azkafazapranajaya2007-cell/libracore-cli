import os
import tempfile
import unittest
import storage
from library_engine import LibrarySystem, LibraryException


class TestLibraryEngine(unittest.TestCase):
    def setUp(self):
        # Gunakan file JSON sementara agar data asli tidak terganggu saat testing
        self.temp_dir = tempfile.TemporaryDirectory()
        self.orig_db_dir = storage.DB_DIR
        self.orig_db_file = storage.DB_FILE

        storage.DB_DIR = self.temp_dir.name
        storage.DB_FILE = os.path.join(self.temp_dir.name, "test_library_db.json")
        self.engine = LibrarySystem()

    def tearDown(self):
        storage.DB_DIR = self.orig_db_dir
        storage.DB_FILE = self.orig_db_file
        self.temp_dir.cleanup()

    def test_add_and_search_book(self):
        added = self.engine.add_book(
            title="Distributed Systems",
            author="Maarten van Steen",
            category="Systems",
            year=2023,
            stock=4,
            description="Principles and paradigms."
        )
        self.assertEqual(added["id"], "BK-005")
        results = self.engine.search_books("Distributed")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["author"], "Maarten van Steen")

    def test_update_and_delete_book(self):
        updated = self.engine.update_book(
            book_id="BK-001",
            title="Clean Architecture (2nd Ed)",
            author="Robert C. Martin",
            category="Software Engineering",
            year=2018,
            stock=10,
            description="Updated edition."
        )
        self.assertEqual(updated["stock"], 10)

        self.engine.delete_book("BK-001")
        self.assertIsNone(self.engine.get_book_by_id("BK-001"))

    def test_filter_by_category(self):
        filtered = self.engine.filter_by_category("Data Engineering")
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0]["id"], "BK-002")

    def test_borrow_history_favorite_and_bookmark(self):
        initial_stock = self.engine.get_book_by_id("BK-003")["stock"]
        self.engine.borrow_or_read_book("BK-003")
        self.assertEqual(self.engine.get_book_by_id("BK-003")["stock"], initial_stock - 1)
        self.assertEqual(len(self.engine.get_history_list()), 1)

        added_fav = self.engine.toggle_favorite("BK-003")
        self.assertTrue(added_fav)
        self.assertEqual(len(self.engine.get_favorites_list()), 1)

        bm = self.engine.set_bookmark("BK-003", 142, "Key takeaway on operating models")
        self.assertEqual(bm["page"], 142)
        self.assertEqual(len(self.engine.get_bookmarks_list()), 1)

    def test_exceptions_on_invalid_operations(self):
        with self.assertRaises(LibraryException) as ctx_id:
            self.engine.delete_book("BK-999")
        self.assertEqual(str(ctx_id.exception), "BOOK_NOT_FOUND")

        with self.assertRaises(LibraryException) as ctx_stock:
            self.engine.add_book("Test Book", "Author", "Tech", 2024, -1, "")
        self.assertEqual(str(ctx_stock.exception), "NEGATIVE_STOCK")

        with self.assertRaises(LibraryException) as ctx_page:
            self.engine.set_bookmark("BK-001", 0, "Invalid page")
        self.assertEqual(str(ctx_page.exception), "INVALID_PAGE")

def test_csv_exports(self):
        with self.assertRaises(LibraryException) as ctx_empty:
            self.engine.export_history_csv(output_dir=self.temp_dir.name)
        self.assertEqual(str(ctx_empty.exception), "NO_HISTORY_TO_EXPORT")

        catalog_csv = self.engine.export_catalog_csv(output_dir=self.temp_dir.name)
        self.assertTrue(os.path.exists(catalog_csv))

        self.engine.borrow_or_read_book("BK-001")
        history_csv = self.engine.export_history_csv(output_dir=self.temp_dir.name)
        self.assertTrue(os.path.exists(history_csv))

if __name__ == "__main__":
    unittest.main(verbosity=2)
