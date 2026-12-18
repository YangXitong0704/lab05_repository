from book import Book
from reader import Reader
class Library:
    def __init__(self):
        self._book = []
        self._reader = []

    @property
    def book(self):
        return self._book.copy()

    @property
    def reader(self):
        return self._reader.copy()

    @property
    def total_kinds(self):
        return len(self._book)

    @property
    def total_copies(self):
        count = 0
        for book in self._book:
            count +=  book.total
        return count

    @property
    def total_borrowed(self):
        count = 0
        for book in self._book:
            count += book.borrowed_count
        return count

    def add_book(self, book):
        if self.find_book_by_id(book.book_id) is not None:
            raise ValueError(f"Book {book.book_id} already exists")
        self._book.append(book)

    def remove_book(self, book_id:str):
        book = self.find_book_by_id(book_id)
        if book is None:
            raise ValueError(f"Book {book_id}  not found, cannot remove")
        self._book.remove(book)

    def add_reader(self, reader: Reader):
        reader_exist = self.find_reader_by_id(reader.reader_id)
        if reader_exist is not None:
            raise ValueError(f"Reader {reader.reader_id} already exists")
        self._reader.append(reader)

    def remove_reader(self, reader_id:str):
        reader = self.find_reader_by_id(reader_id)
        if reader is None:
            raise ValueError(f"Reader {reader_id} not found, cannot remove")
        self._reader.remove(reader)

    def find_book_by_id(self, book_id:str) -> Book | None:
        for b in self._book:
            if b.book_id == book_id:
                return b
        return None

    def find_book_by_name(self, name:str) :
        result = []
        keyword = name.lower()
        for b in self._book:
            if keyword in b.name.lower():
                result.append(b)
        return result

    def find_reader_by_id(self, reader_id:str) -> Reader | None:
        for r in self._reader:
            if r.reader_id == reader_id:
                return r
        return None

    def borrow_book(self, reader_id, book_id):
        reader = self.find_reader_by_id(reader_id)
        book = self.find_book_by_id(book_id)
        if book is None:
             raise ValueError("Book not found")
        if reader is None:
             raise ValueError("Reader not found")
        reader.borrow_book(book)

    def return_book(self, reader_id, book_id):
        reader = self.find_reader_by_id(reader_id)
        book = self.find_book_by_id(book_id)
        if book is None:
            raise ValueError("Book not found")
        if reader is None:
            raise ValueError("Reader not found")
        reader.return_book(book)

    def show_all_books(self):
        if len(self._book) == 0:
            print("No books found")
            return
        for b in self._book:
            print(b)

    def show_all_readers(self):
        if len(self._reader) == 0:
            print("No readers found")
            return
        for r in self._reader:
            print(r)

    def __str__(self):
        return (
            f"Book kinds: {self.total_kinds}\n"
            f"Book copies: {self.total_copies}\n"
            f"Book borrowed: {self.total_borrowed}\n"
            f"Reader count: {len(self._reader)}\n"
        )