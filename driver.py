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
        if choice == 10:
            print("Program exited")
            break
        else:
            print("your choice:",choice)

