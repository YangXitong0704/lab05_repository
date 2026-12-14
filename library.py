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
        self._book.append(book)
