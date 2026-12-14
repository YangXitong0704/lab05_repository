from book import Book
from reader import Reader
class Library:
    def __init__(self):
        self._book = []
        self._reader = []

    @property
    def book(self):
        return self._book

    @property
    def reader(self):
        return self._reader

    @property
    def total
