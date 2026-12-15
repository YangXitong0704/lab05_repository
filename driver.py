from book import Book
from reader import Reader
from library import Library

LINE="-"*50


def show_menu():
    print()
    print(LINE)
    print("            Library Management System")
    print(LINE)
    print(" 1. Add Book           2. Add Reader")
    print(" 3. Borrow Book        4. Return Book")
    print(" 5. List Books         6. Find Book")
    print(" 7. Edit Book          8. Delete Book")
    print(" 0. Exit")
    print(LINE)

def read_int(prompt):
    while True:
        raw=input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("[ERROR]try again")

def main():
    library = Library("Library")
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
            list_book(library)
        elif choice == 6:
            find_book(library)
        elif choice == 7:
            edit_book(library)
        elif choice == 8:
            delete_book(library)
        elif choice == 0:
            print("Program exited")
            break
        else:
            fail("No such option")

def ok(msg):
    print("[OK]"+msg)

def fail(msg):
    print("[FAIL]"+msg)

def read_text(prompt):
    while True:
        raw=input(prompt).strip()
        if raw:
            return raw
        else:
            print("[ERROR]try again")

def add_book(library):
    print("\n--- Add Book ---")  # \n 是换行，和上面的菜单分开
    bid= read_int("Book id: ")

    if library.find_book(bid):
        fail("Book already used")
        return

    title= read_text("Title: ")
    author= read_text("Author: ")
    library.add_book(bid, title, author)

    ok("Book added")

def add_reader(library):
    print("\n--- Add Reader ---")
    rid= read_int("Reader id: ")
    name = read_text("Name: ")
    library.add_reader(rid, name)
    ok("Reader added")

def borrow_book(library):
    print("\n--- Borrow Book ---")
    bid= read_int("Book id: ")
    rid= read_int("Reader id: ")
    book= library.find_book(bid)
    if not book:
        fail("Book not found")
        return
    reader = library.find_reader(rid)
    if not reader:
        fail("Reader not found")
        return
    if book.borrowed==True:
        fail("Book already borrowed")
        return
    library.borrow_book(bid,rid)
    ok("Book borrowed")

def return_book(library):
    print("\n--- Return Book ---")
    bid= read_int("Book id: ")
    book= library.find_book(bid)
    if not book:
        fail("Book not found")
        return
    if not book.borrowed:
        fail("Book not borrowed")
        return
    library.return_book(bid)
    ok("Book returned")

def list_book(library):
    books = library.get_all_books()
    print("\n--- List Books ---")
    print("Books:"+str(len(books)))
    if not books:
        fail("No books found")
        return
    for i,book in enumerate(books,1):
        print(f"{i}.{book}")

def find_book(library):
    bid = read_int("Book id: ")
    book= library.find_book(bid)
    if book:
        print("Book found:",book)
    else:
        fail("Book not found")
        return

def edit_book(library):
    print("\n--- Edit Book ---")
    bid= read_int("Book id: ")
    book= library.find_book(bid)
    if not book:
        fail("Book not found")
        return
    title= read_text("Title: ")
    book.set_title(title)
    ok("Book edited")

def delete_books(library):
    print("\n--- Delete Book ---")
    bid= read_int("Book id: ")
    book= library.find_book(bid)
    if not book:
        fail("Book not found")
        return
    library.delete_book(bid)
    ok("Book deleted")

if __name__ == "__main__":
    main()





