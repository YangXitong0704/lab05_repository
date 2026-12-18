import unittest
from book import Book
from reader import Reader

class TestBook(unittest.TestCase):
    def test_borrow_and_return(self):
        b= Book("001","My father","Tom","ABC press",2000,"literature",5,3)
        b.borrow_book()
        self.assertEqual(b.available,2)
        b.return_book()
        self.assertEqual(b.available,3)

    def test_cannot_borrow_when_no_copy(self):
        b = Book("002","My mother","Tom","ABC press",2000,"literature",5,0)
        with self.assertRaises(ValueError):
            b.borrow_book()

class ReaderTest(unittest.TestCase):
    def test_student_borrow_limit(self):
        r = Reader("001","Alice","student")
        books = [Book(f"00{i}",f"Book{i}","Tom","ABC press",2000,"literature",5,5) for i in range(5)]
        extra = Book("006","B6","Tom","ABC press",2000,"literature",5,5)
        for b in books:
            r.borrow_book(b)
        with self.assertRaises(ValueError):
                r.borrow_book(extra)

    def test_teacher_borrow_limit(self):
        r = Reader("002","Ammy","teacher")
        books = [Book(f"00{i}",f"Book{i}","Tom","ABC press", 2000,"literature",5,5)for i in range(10)]
        extra = Book("011","B11","Tom","ABC press",2000,"literature",5,5)
        for b in books:
            r.borrow_book(b)
        with self.assertRaises(ValueError):
                r.borrow_book(extra)

    def test_cannot_borrow_same_book_twice(self):
        r = Reader("001","Alice","student")
        b = Book("001","My dog","Tom","ABC press",2000,"literature",5,5)
        r.borrow_book(b)
        with self.assertRaises(ValueError):
            r.borrow_book(b)

    def test_return_not_borrowed_book(self):
        r = Reader("003","Alice","student")
        b = Book("003","My dog","Tom","ABC press",2000,"literature",5,5)
        with self.assertRaises(ValueError):
            r.return_book(b)

    def test_return_book_successfully(self):
        r = Reader("003","Alice","student")
        b = Book("003","My dog","Tom","ABC press",2000,"literature",5,5)
        r.borrow_book(b)
        r.return_book(b)
        self.assertEqual(len(r.borrowed_list),0)

    def test_reader_type_invalid(self):
        with self.assertRaises(ValueError):
            Reader("003","Alice","doctor")

    def test_empty_reader_id(self):
        with self.assertRaises(ValueError):
            Reader("","Alice","student")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            Reader("003","","student")

if __name__ == '__main__':
    unittest.main()



