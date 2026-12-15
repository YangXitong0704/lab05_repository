from book import Book
from reader import Reader
class Library:
    def __init__(self, name="library"):
        self._book = []
        self._reader = []

    @property
    def book(self):
        return self._book

    @property
    def reader(self):
        return self._reader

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
            count += book.borrowed
        return count

    def add_book(self, book: Book):
        for b in self._book:
            if b.isbn == book.isbn:
                raise ValueError
            self._book.append(book)

    def add_reader(self, reader: Reader):
        self._reader.append(reader)

    def find_book_by_id(self, book_id):
        for b in self._book:
            if b.book_id == book_id:
                return b
        return None

    def find_book_by_isbn(self, isbn):
        for b in self._book:
            if b.isbn == isbn:
                return b
            return None

    def find_book_by_name(self, name):
        result = []
        for b in self._book:
            if name in b.name:
                return.append(b)
            return result

    def find_reader_by_id(self, reader_id):
        for r in self._reader:
            if r.reader_id == reader_id:
                return r
            return None

    def borrow_book(self, reader_id, book_id):
        reader = self.find_reader_by_id(reader_id)
        book = self.find_book_by_id(book_id)




