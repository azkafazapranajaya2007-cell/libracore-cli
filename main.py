import os
import sys
from library_engine import LibrarySystem, LibraryException

# ANSI Color Codes for clean Ubuntu terminal UI
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
DIM = "\033[2m"

ADMIN_PIN = "admin123"

TEXTS = {
    "EN": {
        "app_title": "LIBRACORE CLI — ONLINE LIBRARY MANAGEMENT SYSTEM",
        "lang_badge": "Language: ENGLISH [EN]",
        "role_menu": [
            "1. Enter as User (Reader Portal)",
            "2. Enter as Admin (Catalog Management)",
            "3. Switch Language (EN <-> ID)",
            "0. Exit Program"
        ],
        "choose": "Select option: ",
        "invalid_choice": "Invalid option. Please enter a number from the menu.",
        "admin_pin_prompt": "Enter Admin PIN (default: admin123): ",
        "wrong_pin": "Access denied: Incorrect Admin PIN.",
        "admin_title": "ADMIN DASHBOARD — CATALOG CONTROL",
        "admin_menu": [
            "1. View All Books",
            "2. Add New Book",
            "3. Update Book Data",
            "4. Delete Book",
            "5. Search Books",
            "6. Filter by Category",
            "7. Export Catalog Report (CSV)",
            "8. Switch Language (EN <-> ID)",
            "0. Back to Main Portal"
        ],
        "user_title": "USER PORTAL — DIGITAL LIBRARY",
        "user_menu": [
            "1. Browse All Books",
            "2. Search Books (Title / Author / ID)",
            "3. Filter Books by Category",
            "4. Borrow / Read Book (Logs to History)",
            "5. Add / Remove Favorite Book",
            "6. Set / Update Reading Bookmark",
            "7. View My Favorites",
            "8. View My Bookmarks",
            "9. View Reading History",
            "10. Export Reading History (CSV)",
            "11. Switch Language (EN <-> ID)",
            "0. Back to Main Portal"
        ],
        "col_id": "ID",
        "col_title": "TITLE",
        "col_author": "AUTHOR",
        "col_cat": "CATEGORY",
        "col_year": "YEAR",
        "col_stock": "STOCK",
        "no_books": "No books found matching your criteria.",
        "prompt_id": "Enter Book ID (e.g., BK-001): ",
        "prompt_title": "Book Title: ",
        "prompt_author": "Author Name: ",
        "prompt_cat": "Category: ",
        "prompt_year": "Publication Year: ",
        "prompt_stock": "Available Stock: ",
        "prompt_desc": "Short Description (optional): ",
        "prompt_search": "Enter keyword (Title, Author, or ID): ",
        "prompt_page": "Current Page Number: ",
        "prompt_note": "Bookmark Note (optional): ",
        "leave_blank": "(Leave blank to keep current value)",
        "succ_add": "Book successfully added to catalog!",
        "succ_upd": "Book details successfully updated!",
        "succ_del": "Book permanently deleted from catalog.",
        "succ_borrow": "Book checked out! Entry recorded in your reading history.",
        "succ_fav_add": "Added to your Favorites!",
        "succ_fav_rem": "Removed from your Favorites.",
        "succ_bm": "Bookmark saved successfully!",
        "succ_export": "Report successfully exported to:",
        "hist_title": "READING & BORROW HISTORY",
        "fav_title": "MY FAVORITE BOOKS",
        "bm_title": "MY READING BOOKMARKS",
        "empty_list": "No records available yet.",
        "cat_avail": "Available Categories:",
        "err_number": "Input Error: Please enter a valid integer number.",
        "err_EMPTY_FIELDS": "Validation Error: Title, Author, and Category cannot be empty.",
        "err_INVALID_YEAR": "Validation Error: Please enter a realistic publication year.",
        "err_NEGATIVE_STOCK": "Validation Error: Stock cannot be negative.",
        "err_BOOK_NOT_FOUND": "Not Found: No book exists with that ID.",
        "err_OUT_OF_STOCK": "Unavailable: This book is currently out of stock.",
        "err_INVALID_PAGE": "Validation Error: Page number must be greater than 0.",
        "err_NO_HISTORY_TO_EXPORT": "Export Failed: Your reading history is currently empty.",
        "press_enter": "\nPress [Enter] to continue...",
        "goodbye": "Thank you for using LibraCore CLI. Goodbye!"
    },
    "ID": {
        "app_title": "LIBRACORE CLI — SISTEM MANAJEMEN PERPUSTAKAAN ONLINE",
        "lang_badge": "Bahasa: INDONESIA [ID]",
        "role_menu": [
            "1. Masuk sebagai User (Portal Pembaca)",
            "2. Masuk sebagai Admin (Kelola Katalog)",
            "3. Ganti Bahasa / Switch Language (ID <-> EN)",
            "0. Keluar Program"
        ],
        "choose": "Pilih menu: ",
        "invalid_choice": "Pilihan tidak valid. Masukkan angka sesuai menu.",
        "admin_pin_prompt": "Masukkan PIN Admin (default: admin123): ",
        "wrong_pin": "Akses ditolak: PIN Admin salah.",
        "admin_title": "DASHBOARD ADMIN — KONTROL KATALOG",
        "admin_menu": [
            "1. Lihat Semua Buku",
            "2. Tambah Buku Baru",
            "3. Ubah Data Buku",
            "4. Hapus Buku",
            "5. Cari Buku",
            "6. Filter Berdasarkan Kategori",
            "7. Ekspor Laporan Katalog (CSV)",
            "8. Ganti Bahasa / Switch Language (ID <-> EN)",
            "0. Kembali ke Portal Utama"
        ],
        "user_title": "PORTAL USER — PERPUSTAKAAN DIGITAL",
        "user_menu": [
            "1. Lihat Semua Koleksi Buku",
            "2. Cari Buku (Judul / Penulis / ID)",
            "3. Filter Buku Berdasarkan Kategori",
            "4. Pinjam / Baca Buku (Tercatat di Riwayat)",
            "5. Tambah / Hapus Buku Favorit",
            "6. Pasang / Perbarui Bookmark Halaman",
            "7. Lihat Daftar Favorit Saya",
            "8. Lihat Daftar Bookmark Saya",
            "9. Lihat Riwayat Baca / Pinjam",
            "10. Ekspor Riwayat Baca (CSV)",
            "11. Ganti Bahasa / Switch Language (ID <-> EN)",
            "0. Kembali ke Portal Utama"
        ],
        "col_id": "ID",
        "col_title": "JUDUL BUKU",
        "col_author": "PENULIS",
        "col_cat": "KATEGORI",
        "col_year": "TAHUN",
        "col_stock": "STOK",
        "no_books": "Tidak ada buku yang sesuai dengan pencarian.",
        "prompt_id": "Masukkan ID Buku (contoh: BK-001): ",
        "prompt_title": "Judul Buku: ",
        "prompt_author": "Nama Penulis: ",
        "prompt_cat": "Kategori: ",
        "prompt_year": "Tahun Terbit: ",
        "prompt_stock": "Jumlah Stok: ",
        "prompt_desc": "Deskripsi Singkat (opsional): ",
        "prompt_search": "Masukkan kata kunci (Judul, Penulis, atau ID): ",
        "prompt_page": "Nomor Halaman Terakhir Dibaca: ",
        "prompt_note": "Catatan Bookmark (opsional): ",
        "leave_blank": "(Kosongkan jika tidak ingin mengubah)",
        "succ_add": "Buku berhasil ditambahkan ke katalog!",
        "succ_upd": "Data buku berhasil diperbarui!",
        "succ_del": "Buku berhasil dihapus dari katalog.",
        "succ_borrow": "Buku berhasil dipinjam! Tercatat di riwayat baca Anda.",
        "succ_fav_add": "Ditambahkan ke daftar Favorit!",
        "succ_fav_rem": "Dihapus dari daftar Favorit.",
        "succ_bm": "Bookmark berhasil disimpan!",
        "succ_export": "Laporan berhasil diekspor ke:",
        "hist_title": "RIWAYAT PEMINJAMAN & BACA",
        "fav_title": "DAFTAR BUKU FAVORIT SAYA",
        "bm_title": "DAFTAR BOOKMARK SAYA",
        "empty_list": "Belum ada data tercatat.",
        "cat_avail": "Kategori Tersedia:",
        "err_number": "Error Input: Harap masukkan angka bulat yang valid.",
        "err_EMPTY_FIELDS": "Error Validasi: Judul, Penulis, dan Kategori wajib diisi.",
        "err_INVALID_YEAR": "Error Validasi: Masukkan tahun terbit yang valid.",
        "err_NEGATIVE_STOCK": "Error Validasi: Stok tidak boleh bernilai negatif.",
        "err_BOOK_NOT_FOUND": "Tidak Ditemukan: ID buku tersebut tidak ada di sistem.",
        "err_OUT_OF_STOCK": "Stok Habis: Buku ini sedang tidak tersedia.",
        "err_INVALID_PAGE": "Error Validasi: Nomor halaman harus lebih dari 0.",
        "err_NO_HISTORY_TO_EXPORT": "Gagal Ekspor: Riwayat baca Anda masih kosong.",
        "press_enter": "\nTekan [Enter] untuk melanjutkan...",
        "goodbye": "Terima kasih telah menggunakan LibraCore CLI. Sampai jumpa!"
    }
}


class CLIApp:
    def __init__(self):
        self.engine = LibrarySystem()
        self.lang = "EN"

    def t(self, key: str):
        return TEXTS[self.lang][key]

    def switch_language(self):
        self.lang = "ID" if self.lang == "EN" else "EN"

    def clear(self):
        os.system("cls" if os.name == "nt" else "clear")

    def pause(self):
        input(f"{DIM}{self.t('press_enter')}{RESET}")

    def print_header(self, subtitle: str = ""):
        self.clear()
        print(f"{CYAN}{BOLD}{'=' * 82}{RESET}")
        print(f"{CYAN}{BOLD}  {self.t('app_title')}{RESET}")
        print(f"{YELLOW}  {self.t('lang_badge')}{RESET}")
        if subtitle:
            print(f"{GREEN}  >> {subtitle}{RESET}")
        print(f"{CYAN}{BOLD}{'=' * 82}{RESET}\n")

    def render_books_table(self, books: list):
        if not books:
            print(f"{YELLOW}{self.t('no_books')}{RESET}")
            return

        header = (
            f"{BOLD}{'ID':<8} | {self.t('col_title'):<30} | {self.t('col_author'):<20} | "
            f"{self.t('col_cat'):<22} | {self.t('col_year'):<6} | {self.t('col_stock'):<5}{RESET}"
        )
        print(header)
        print("-" * 105)
        for b in books:
            title = (b["title"][:27] + "...") if len(b["title"]) > 30 else b["title"]
            author = (b["author"][:17] + "...") if len(b["author"]) > 20 else b["author"]
            cat = (b["category"][:19] + "...") if len(b["category"]) > 22 else b["category"]
            stock_color = GREEN if b["stock"] > 0 else RED
            print(
                f"{b['id']:<8} | {title:<30} | {author:<20} | "
                f"{cat:<22} | {b['year']:<6} | {stock_color}{b['stock']:<5}{RESET}"
            )
        print("-" * 105)

    def handle_exception(self, exc: Exception):
        if isinstance(exc, ValueError):
            print(f"\n{RED}{self.t('err_number')}{RESET}")
        elif isinstance(exc, LibraryException):
            msg_key = f"err_{str(exc)}"
            print(f"\n{RED}{self.t(msg_key)}{RESET}")
        else:
            print(f"\n{RED}Unexpected Error: {exc}{RESET}")

    def run(self):
        while True:
            self.print_header()
            for item in self.t("role_menu"):
                print(f"  {item}")
            choice = input(f"\n{BOLD}{self.t('choose')}{RESET}").strip()

            if choice == "1":
                self.user_loop()
            elif choice == "2":
                pin = input(f"\n{self.t('admin_pin_prompt')}").strip()
                if pin == ADMIN_PIN:
                    self.admin_loop()
                else:
                    print(f"{RED}{self.t('wrong_pin')}{RESET}")
                    self.pause()
            elif choice == "3":
                self.switch_language()
            elif choice == "0":
                print(f"\n{GREEN}{self.t('goodbye')}{RESET}")
                sys.exit(0)
            else:
                print(f"{RED}{self.t('invalid_choice')}{RESET}")
                self.pause()

    def admin_loop(self):
        while True:
            self.print_header(self.t("admin_title"))
            for item in self.t("admin_menu"):
                print(f"  {item}")
            choice = input(f"\n{BOLD}{self.t('choose')}{RESET}").strip()

            try:
                if choice == "1":
                    self.print_header(self.t("admin_title"))
                    self.render_books_table(self.engine.get_all_books())
                    self.pause()

                elif choice == "2":
                    self.print_header(self.t("admin_title"))
                    title = input(self.t("prompt_title"))
                    author = input(self.t("prompt_author"))
                    cat = input(self.t("prompt_cat"))
                    year = int(input(self.t("prompt_year")))
                    stock = int(input(self.t("prompt_stock")))
                    desc = input(self.t("prompt_desc"))
                    added = self.engine.add_book(title, author, cat, year, stock, desc)
                    print(f"\n{GREEN}{self.t('succ_add')} [{added['id']}]{RESET}")
                    self.pause()

                elif choice == "3":
                    self.print_header(self.t("admin_title"))
                    self.render_books_table(self.engine.get_all_books())
                    book_id = input(f"\n{self.t('prompt_id')}")
                    existing = self.engine.get_book_by_id(book_id)
                    if not existing:
                        raise LibraryException("BOOK_NOT_FOUND")
                    print(f"{DIM}{self.t('leave_blank')}{RESET}")
                    title = input(f"{self.t('prompt_title')}[{existing['title']}] ")
                    author = input(f"{self.t('prompt_author')}[{existing['author']}] ")
                    cat = input(f"{self.t('prompt_cat')}[{existing['category']}] ")
                    year_in = input(f"{self.t('prompt_year')}[{existing['year']}] ").strip()
                    stock_in = input(f"{self.t('prompt_stock')}[{existing['stock']}] ").strip()
                    desc = input(f"{self.t('prompt_desc')}[{existing['description']}] ")

                    year = int(year_in) if year_in else existing["year"]
                    stock = int(stock_in) if stock_in else existing["stock"]
                    self.engine.update_book(book_id, title, author, cat, year, stock, desc)
                    print(f"\n{GREEN}{self.t('succ_upd')}{RESET}")
                    self.pause()

                elif choice == "4":
                    self.print_header(self.t("admin_title"))
                    self.render_books_table(self.engine.get_all_books())
                    book_id = input(f"\n{self.t('prompt_id')}")
                    self.engine.delete_book(book_id)
                    print(f"\n{GREEN}{self.t('succ_del')}{RESET}")
                    self.pause()

                elif choice == "5":
                    self.print_header(self.t("admin_title"))
                    kw = input(self.t("prompt_search"))
                    print()
                    self.render_books_table(self.engine.search_books(kw))
                    self.pause()

                elif choice == "6":
                    self.filter_view(self.t("admin_title"))

                elif choice == "7":
                    path = self.engine.export_catalog_csv()
                    print(f"\n{GREEN}{self.t('succ_export')} {CYAN}{path}{RESET}")
                    self.pause()

                elif choice == "8":
                    self.switch_language()

                elif choice == "0":
                    break
                else:
                    print(f"{RED}{self.t('invalid_choice')}{RESET}")
                    self.pause()

            except Exception as e:
                self.handle_exception(e)
                self.pause()

    def user_loop(self):
        while True:
            self.print_header(self.t("user_title"))
            for item in self.t("user_menu"):
                print(f"  {item}")
            choice = input(f"\n{BOLD}{self.t('choose')}{RESET}").strip()

            try:
                if choice == "1":
                    self.print_header(self.t("user_title"))
                    self.render_books_table(self.engine.get_all_books())
                    self.pause()

                elif choice == "2":
                    self.print_header(self.t("user_title"))
                    kw = input(self.t("prompt_search"))
                    print()
                    self.render_books_table(self.engine.search_books(kw))
                    self.pause()

                elif choice == "3":
                    self.filter_view(self.t("user_title"))

                elif choice == "4":
                    self.print_header(self.t("user_title"))
                    self.render_books_table(self.engine.get_all_books())
                    book_id = input(f"\n{self.t('prompt_id')}")
                    self.engine.borrow_or_read_book(book_id)
                    print(f"\n{GREEN}{self.t('succ_borrow')}{RESET}")
                    self.pause()

                elif choice == "5":
                    self.print_header(self.t("user_title"))
                    self.render_books_table(self.engine.get_all_books())
                    book_id = input(f"\n{self.t('prompt_id')}")
                    added = self.engine.toggle_favorite(book_id)
                    msg = self.t("succ_fav_add") if added else self.t("succ_fav_rem")
                    print(f"\n{GREEN}{msg}{RESET}")
                    self.pause()

                elif choice == "6":
                    self.print_header(self.t("user_title"))
                    self.render_books_table(self.engine.get_all_books())
                    book_id = input(f"\n{self.t('prompt_id')}")
                    page = int(input(self.t("prompt_page")))
                    note = input(self.t("prompt_note"))
                    self.engine.set_bookmark(book_id, page, note)
                    print(f"\n{GREEN}{self.t('succ_bm')}{RESET}")
                    self.pause()

                elif choice == "7":
                    self.print_header(self.t("fav_title"))
                    self.render_books_table(self.engine.get_favorites_list())
                    self.pause()

                elif choice == "8":
                    self.print_header(self.t("bm_title"))
                    bms = self.engine.get_bookmarks_list()
                    if not bms:
                        print(f"{YELLOW}{self.t('empty_list')}{RESET}")
                    else:
                        for bm in bms:
                            print(
                                f"  [{CYAN}{bm['book_id']}{RESET}] {BOLD}{bm['title']}{RESET} "
                                f"— Page {GREEN}{bm['page']}{RESET} | Note: {bm['note']} ({DIM}{bm['updated_at']}{RESET})"
                            )
                    self.pause()

                elif choice == "9":
                    self.print_header(self.t("hist_title"))
                    hist = self.engine.get_history_list()
                    if not hist:
                        print(f"{YELLOW}{self.t('empty_list')}{RESET}")
                    else:
                        for idx, h in enumerate(hist, 1):
                            print(f"  {idx}. [{CYAN}{h['book_id']}{RESET}] {h['title']} — {DIM}{h['timestamp']}{RESET}")
                    self.pause()

                elif choice == "10":
                    path = self.engine.export_history_csv()
                    print(f"\n{GREEN}{self.t('succ_export')} {CYAN}{path}{RESET}")
                    self.pause()

                elif choice == "11":
                    self.switch_language()

                elif choice == "0":
                    break
                else:
                    print(f"{RED}{self.t('invalid_choice')}{RESET}")
                    self.pause()

            except Exception as e:
                self.handle_exception(e)
                self.pause()

    def filter_view(self, subtitle: str):
        self.print_header(subtitle)
        cats = self.engine.get_categories()
        print(f"{BOLD}{self.t('cat_avail')}{RESET}")
        for idx, c in enumerate(cats, 1):
            print(f"  {idx}. {c}")
        cat_in = input(f"\n{self.t('prompt_cat')}").strip()
        if cat_in.isdigit() and 1 <= int(cat_in) <= len(cats):
            selected_cat = cats[int(cat_in) - 1]
        else:
            selected_cat = cat_in
        print()
        self.render_books_table(self.engine.filter_by_category(selected_cat))
        self.pause()


if __name__ == "__main__":
    app = CLIApp()
    app.run()
