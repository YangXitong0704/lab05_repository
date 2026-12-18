from book import Book
class Reader:
    def __init__(self, reader_id:str, name:str, reader_type:str):
        self.reader_id = reader_id
        self.name = name
        self.reader_type = reader_type
        self._borrowed_list = []

    @property
    def reader_id(self):
        return self._reader_id

    @reader_id.setter
    def reader_id(self, value):
        if not isinstance(value, str):
            raise TypeError("Reader ID must be a string.")
        if not str(value).strip():
            raise ValueError("Reader ID cannot be empty.")
        self._reader_id = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
       if not isinstance(value, str):
           raise TypeError("Reader name must be string.")
       if not value.strip():
            raise ValueError("Reader name must not be empty.")
       self._name = value

    @property
    def reader_type(self):
        return self._reader_type

    @reader_type.setter
    def reader_type(self, value):
        t = value.lower()
        if t == "teacher":
            self._max = 10
        elif t == "student":
            self._max = 5
        else:
            raise ValueError(f"Reader type must be teacher or student.")
        self._reader_type = t

    @property
    def max(self):
        return self._max

    @property
    def borrowed_list(self):
        return self._borrowed_list.copy()

    @property
    def count_borrowed_list(self):
        return len(self._borrowed_list)

    @property
    def is_reach_limit(self):
        return self.count_borrowed_list >= self._max

    def borrow_book(self,book_a:Book):
        if book_a in self._borrowed_list:
            raise ValueError(f"Reader {self.name} has already borrowed this book. Cannot borrow again.")
        if self.is_reach_limit:
            raise ValueError(f"Reader {self.name} has reached the borrowing limit of {self._max}. Cannot borrow more.")
        book_a.borrow_book()
        self._borrowed_list.append(book_a)

    def return_book(self,book_a:Book):
        if book_a not in self._borrowed_list:
            raise ValueError(f"Reader {self.name} has not borrowed this book. Return failed.")
        book_a.return_book()
        self._borrowed_list.remove(book_a)

    def show_borrowed(self):
        if not self._borrowed_list:
            print(f"{self.name} has not borrowed any books.")
            return
        print(f"\n{self.name}'s borrowed list:")
        for idx, book in enumerate(self._borrowed_list,1):
            print(f"{idx},{book}")

    def __str__(self):
        return (
            f"ReaderID:{self.reader_id}\n"
            f"Name:{self.name}\n"
            f"Type:{self._reader_type}\n"
            f"Borrowed count:{self.count_borrowed_list}")