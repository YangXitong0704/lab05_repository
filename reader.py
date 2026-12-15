from book import Book
class Reader:
    def __init__(self, reader_id, name, reader_type):
        self.reader_id = reader_id
        self.name = name
        self._reader_type = reader_type
        if reader_type == "teacher":
            self._max = 10
        elif reader_type == "student":
            self._max = 5
        else:
            raise TypeError("读者类型只能是“student”或“teacher”。")
        self._borrowed_list = []

    @property
    def reader_id(self):
        return self._reader_id

    @reader_id.setter
    def reader_id(self, value):
        if not str(value).strip():
            raise ValueError("编号不能为空。")
        self._reader_id = value

    @property
    def name(self):
        return self.name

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
    def limit(self):
        return self.count_borrowed_list >= self._max

    def borrow_book(self,book_a):
        if book_a in self._borrowed_list:
            raise ValueError(f"读者{self.name}已借阅过这本书，不可重复借阅。")
        if self.limit:
            raise ValueError(f"读者{self.name}已达到借书上限{self._max}本，不可再借阅。")
        self._borrowed_list.append(book_a)

    def return_book(self,book_a):
        if book_a not in self._borrowed_list:
            raise ValueError(f"读者{self.name}没有借阅该本书，无法归还。")
        self._borrowed_list.remove(book_a)

    def show_borrowed(self):
        if not self._borrowed_list:
            print(f"{self.name}没有借阅图书。")
            return
        print(f"\n{self.name}的借阅列表：")
        for idx, book in enumerate(self._borrowed_list,1):
            print(f"{idx},{book}")

    def __str__(self):
        return f"readerID:{self.reader_id},name{self.name},type{self._reader_type}"