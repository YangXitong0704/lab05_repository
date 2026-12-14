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
    print(" 5. Search Books       6. Search Readers")
    print(" 7. Statistics         8. Edit Book")
    print(" 9. Delete Book        10. Exit")
    print(LINE)

def main():
    show_menu()

if __name__ == "__main__":
    main()
