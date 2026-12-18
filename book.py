class Book:
    def __init__(self,book_id:str,name:str,author:str,press:str,year:int,category:str,total:int,available:int):
        self.book_id = book_id
        self._name = name
        self._author = author
        self._press = press
        self.year = year
        self._category = category
        self._total = total
        self._available = available
        self._borrow_times = 0

    def purchase(self,add_number):
        if not isinstance(add_number,int) or add_number <= 0:
            raise ValueError("The purchase amount must be positive.")
        self._available += add_number
        self._total += add_number

    def discard(self,remove_number):
        if not isinstance(remove_number,int) or remove_number <= 0:
            raise ValueError("The discard amount must be positive.")
        if remove_number > self._available:
            raise ValueError("The discard amount cannot be greater than available amount.")
        self._available -= remove_number
        self._total -= remove_number

    def borrow_book(self):
        if self._available <= 0:
            raise ValueError("The book cannot be borrowed")
        self._available -= 1
        self._borrow_times += 1

    def return_book(self):
        if self._available >=self._total:
            raise ValueError("All copies are already on the shelf,no need to return.")
        self._available += 1

    @property
    def book_id(self):
        return self._book_id

    @book_id.setter
    def book_id(self,value):
        if not isinstance(value,str) or len(value.strip()) == 0:
            raise ValueError("The book id must be a non-empty string.")
        self._book_id = value.strip()

    @property
    def name(self):
        return self._name

    @property
    def author(self):
        return self._author

    @property
    def press(self):
        return self._press

    @property
    def year(self):
        return self._year

    @year.setter
    def year(self,value):
        if not isinstance(value,int):
            raise ValueError("The year must be an integer.")
        if value < 1000 or value > 2026:
            raise ValueError("The year is invalid.")
        self._year = value

    @property
    def category(self):
        return self._category

    @property
    def total(self):
        return self._total

    @property
    def available(self):
        return self._available

    @property
    def borrowed_count(self):
        return self._total - self._available

    @property
    def can_borrow(self):
        return self._available > 0

    @property
    def borrow_times(self):
        return self._borrow_times

    def __str__(self):
        return(f"Book(\n"
               f"Bid: {self._book_id}\n"
               f"Name: {self._name}\n"
               f"Author: {self._author}\n"
               f"Press: {self._press}\n"
               f"Year: {self._year}\n"
               f"Category: {self._category}\n"
               f"Total: {self._total}\n"
               f"Available: {self._available}\n"
               f"Borrowed: {self.borrowed_count}\n"
               f"Total borrow times: {self.borrow_times}\n"
               f")")
