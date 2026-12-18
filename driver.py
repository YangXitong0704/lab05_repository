from book import Book
from reader import Reader
from library import Library

LINE = "-" * 50

def show_menu():
    print()
    print(LINE)
    print("            Library Management System")
    print(LINE)
    print(" 1. Add Book           2. Add Reader")
    print(" 3. Borrow Book        4. Return Book")
    print(" 5. List Books         6. Find Book")
    print(" 7. Edit Book          8. Delete Book")
    print(" 9. Delete Reader      10. Find Book By Name(fuzzy search)")
    print(" 0. Exit")
    print(LINE)

def read_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("[ERROR]try again")
def read_text(prompt):
    while True:
        raw = input(prompt).strip()
        if raw:
            return raw
        else:
            print("[ERROR]try again")

def ok(msg):
    print("[OK]" + msg)

def fail(msg):
    print("[FAIL]" + msg)

def add_book(library):
    print("\n--- Add Book ---")
    bid = read_text("Book id: ")
    name = read_text("Book name: ")
    author = read_text("Author: ")
    press = read_text("Press: ")
    year = read_int("Year: ")
    category = read_text("Category: ")
    total = read_int("Total copies: ")
    try:
        library.add_book(Book(bid, name, author, press, year, category, total, total))
        ok("Book added")
    except ValueError as e:
        fail(str(e))

def add_reader(library):
    print("\n--- Add Reader ---")
    rid = read_text("Reader id: ")
    name = read_text("Name: ")
    rtype = read_text("Type (student/teacher): ")
    try:
        library.add_reader(Reader(rid, name, rtype))
        ok("Reader added")
    except ValueError as e:
        fail(str(e))

def borrow_book(library):
    print("\n--- Borrow Book ---")
    bid = read_text("Book id: ")
    rid = read_text("Reader id: ")
    try:
        library.borrow_book(rid, bid)
        ok("Book borrowed")
    except ValueError as e:
        fail(str(e))

def return_book(library):
    print("\n--- Return Book ---")
    bid = read_text("Book id: ")
    rid = read_text("Reader id: ")
    try:
        library.return_book(rid, bid)
        ok("Book returned")
    except ValueError as e:
        fail(str(e))

def list_books(library):
    books = library.book
    print("\n--- List Books ---")
    print("Books:" + str(len(books)))
    if not books:
        fail("No books found")
        return
    for i, book in enumerate(books, 1):
        print(f"{i}. {book.book_id}  {book.name}  {book.author}  available:{book.available}")

def find_book(library):
    bid = read_text("Book id: ")
    book = library.find_book_by_id(bid)
    if book:
        print("Book found:", book)
    else:
        fail("Book not found")

def edit_book(library):
    print("\n--- Edit Book ---")
    bid = read_text("Book id: ")
    book = library.find_book_by_id(bid)
    if not book:
        fail("Book not found")
        return
    year = read_int("New year: ")
    book.year = year
    ok("Book edited")

def delete_book(library):
    print("\n--- Delete Book ---")
    bid = read_text("Book id: ")
    try:
        library.remove_book(bid)
        ok("Book deleted")
    except ValueError as e:
        fail(str(e))

def delete_reader(library):
    print("\n--- Delete Reader ---")
    rid = read_text("Reader id: ")
    try:
        reader = library.find_reader_by_id(rid)
        if reader is not None:
            library.remove_reader(rid)
            ok("Reader deleted")
        else:
            fail("Reader not found")
    except ValueError as e:
        fail(str(e))

def find_book_by_name(library):
    print("\n--- Find Book by name ---")
    keyword = read_text(" Book name keyword: ")
    result = library.find_book_by_name(keyword)
    if not result:
        fail("Book not found")
        return
    print(f"Found {len(result)} books:")
    for b in result:
        print(f"{b.book_id}  {b.name}  {b.author}  available:{b.available}")

def main():
    library = Library()
    while True:
        show_menu()
        choice = read_int("Enter your choice: ")
        if choice == 1:
            add_book(library)
        elif choice == 2:
            add_reader(library)
        elif choice == 3:
            borrow_book(library)
        elif choice == 4:
            return_book(library)
        elif choice == 5:
            list_books(library)
        elif choice == 6:
            find_book(library)
        elif choice == 7:
            edit_book(library)
        elif choice == 8:
            delete_book(library)
        elif choice == 9:
            delete_reader(library)
        elif choice == 10:
            find_book_by_name(library)
        elif choice == 0:
            print("Program exited")
            break
        else:
            fail("No such option")

if __name__ == "__main__":
    main()