FILE_NAME = "books.txt"
LOAN_DAYS = 14
RATE_1 = 5
RATE_2 = 10
RATE_3 = 20

DEFAULT_BOOKS = [
    (101, "Python Crash Course", "Eric Matthes"),
    (102, "Automate the Boring Stuff", "Al Sweigart"),
    (103, "Introduction to Algorithms", "Thomas Cormen"),
    (104, "Clean Code", "Robert Martin"),
    (105, "The Pragmatic Programmer", "Andrew Hunt"),
]


class Book:
    def __init__(self, book_id, title, author, status="Available",
                 borrower="", issue_day=0, due_day=0):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.status = status
        self.borrower = borrower
        self.issue_day = issue_day
        self.due_day = due_day

    def is_available(self):
        return self.status == "Available"

    def to_line(self):
        return (str(self.book_id) + "|" + self.title + "|" + self.author + "|"
                + self.status + "|" + self.borrower + "|"
                + str(self.issue_day) + "|" + str(self.due_day))


def save_books(books):
    with open(FILE_NAME, "w") as file:
        for book in books:
            file.write(book.to_line() + "\n")


def load_books():
    books = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) == 7:
                    books.append(Book(int(parts[0]), parts[1], parts[2], parts[3],
                                      parts[4], int(parts[5]), int(parts[6])))
    except FileNotFoundError:
        for item in DEFAULT_BOOKS:
            books.append(Book(item[0], item[1], item[2]))
        save_books(books)
    return books


def find_book(books, book_id):
    for book in books:
        if book.book_id == book_id:
            return book
    return None


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value.replace("|", "-")
        print("Input cannot be empty.")


def read_number(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Please enter a positive whole number.")


def calculate_fine(days_late):
    if days_late <= 0:
        return 0
    elif days_late <= 7:
        return days_late * RATE_1
    elif days_late <= 14:
        return 7 * RATE_1 + (days_late - 7) * RATE_2
    else:
        return 7 * RATE_1 + 7 * RATE_2 + (days_late - 14) * RATE_3


def add_book(books):
    book_id = read_number("Book ID: ")
    if find_book(books, book_id) is not None:
        print("A book with this ID already exists.")
        return
    title = read_text("Title: ")
    author = read_text("Author: ")
    books.append(Book(book_id, title, author))
    save_books(books)
    print("Book added successfully.")


def issue_book(books):
    book_id = read_number("Book ID: ")
    book = find_book(books, book_id)
    if book is None:
        print("Book not found.")
        return
    if not book.is_available():
        print("This book is already issued to " + book.borrower + ".")
        return
    borrower = read_text("Borrower name: ")
    issue_day = read_number("Issue day number (for example 1): ")
    book.status = "Issued"
    book.borrower = borrower
    book.issue_day = issue_day
    book.due_day = issue_day + LOAN_DAYS
    save_books(books)
    print("Book issued to " + borrower + ". Due on day " + str(book.due_day) + ".")


def return_book(books):
    book_id = read_number("Book ID: ")
    book = find_book(books, book_id)
    if book is None:
        print("Book not found.")
        return
    if book.is_available():
        print("This book is not currently issued.")
        return
    return_day = read_number("Return day number: ")
    if return_day < book.issue_day:
        print("Return day cannot be before the issue day.")
        return
    days_late = return_day - book.due_day
    fine = calculate_fine(days_late)
    borrower = book.borrower
    book.status = "Available"
    book.borrower = ""
    book.issue_day = 0
    book.due_day = 0
    save_books(books)
    print("Book returned by " + borrower + ".")
    if fine > 0:
        print("Returned " + str(days_late) + " days late. Fine: Rs " + str(fine))
    else:
        print("No fine.")


def view_records(books):
    available_count = 0
    issued_count = 0

    print("\n===== AVAILABLE BOOKS =====")
    for book in books:
        if book.is_available():
            print(book.book_id, "-", book.title, "by", book.author)
            available_count += 1
    if available_count == 0:
        print("No books available.")

    print("\n===== ISSUED BOOKS =====")
    for book in books:
        if not book.is_available():
            print(book.book_id, "-", book.title, "| Borrower:", book.borrower,
                  "| Due day:", book.due_day)
            issued_count += 1
    if issued_count == 0:
        print("No books issued.")

    print("\nTotal books:", len(books))
    print("Available:", available_count)
    print("Issued:", issued_count)


def main():
    books = load_books()
    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. View Records")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_book(books)
        elif choice == "2":
            issue_book(books)
        elif choice == "3":
            return_book(books)
        elif choice == "4":
            view_records(books)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")


main()
