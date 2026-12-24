
from datetime import date

from models import Author, Genre, Book, ReadingSession

from sample_data import (
    get_sample_books,
    get_sample_sessions,
    show_comprehensions
)

from external_data import get_external_books

from analytics import (
    calculate_pages_per_day,
    calculate_reading_streak,
    calculate_genre_preferences,
    calculate_completion_rate
)

from data_manager import DataManager
from file_manager import FileManager
from reports import generate_report

from analysis import run_co3_analysis


# Initialize project
manager = DataManager()
files = FileManager()

# Load sample records
manager.books = get_sample_books()
manager.sessions = get_sample_sessions()


# 1. Display Books
def show_books():

    print("\n========== MY BOOKS ==========")

    if not manager.books:
        print("No books available.")
        return

    for book in manager.books:
        print(
            "\nTitle:", book.title,
            "\nAuthor:", book.author.name,
            "\nGenre:", book.genre.name,
            "\nPages:", book.pages_read,
            "/", book.total_pages,
            "\nStatus:",
            "Completed" if book.is_completed else "In Progress"
        )


# 2. Display Analytics
def show_analytics():

    print("\n========== READING ANALYTICS ==========")

    print(
        "Average Pages Per Day:",
        calculate_pages_per_day(manager.sessions)
    )

    print(
        "Longest Reading Streak:",
        calculate_reading_streak(manager.sessions),
        "days"
    )

    print(
        "Genre Preferences:",
        calculate_genre_preferences(manager.books)
    )

    print(
        "Completion Rate:",
        round(calculate_completion_rate(manager.books), 2),
        "%"
    )


# 3. Add Book
def add_book():

    print("\n========== ADD BOOK ==========")

    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    genre = input("Enter genre: ").strip()

    try:
        total_pages = int(input("Enter total pages: "))

        book = Book(
            title,
            Author(author),
            Genre(genre),
            total_pages
        )

        if manager.add_book(book):
            print("Book added successfully.")

    except ValueError as error:
        print("Invalid input:", error)


# 4. Search Book
def search_book():

    title = input("\nEnter book title to search: ").strip()

    book = manager.search_book(title)

    if book:
        print("\nBook Found!")
        print("Title:", book.title)
        print("Author:", book.author.name)
        print("Genre:", book.genre.name)
        print("Pages:", book.pages_read, "/", book.total_pages)
        print("Completed:", book.is_completed)

    else:
        print("Book not found.")


# 5. Update Book Pages
def update_book():

    title = input("\nEnter book title: ").strip()

    try:
        pages = int(input("Enter additional pages read: "))

        if manager.update_book(title, pages):
            print("Book updated successfully.")
        else:
            print("Book not found.")

    except ValueError as error:
        print("Invalid input:", error)


# 6. Add Reading Session
def add_reading_session():

    print("\n========== ADD READING SESSION ==========")

    title = input("Enter book title: ").strip()

    try:
        pages = int(input("Enter pages read: "))
        minutes = int(input("Enter reading time in minutes: "))

        session = ReadingSession(
            title,
            date.today(),
            pages,
            minutes
        )

        if manager.add_session(session):
            print("Reading session added successfully.")

    except ValueError as error:
        print("Invalid input:", error)


# 7. View Reading Sessions
def view_sessions():

    print("\n========== READING SESSIONS ==========")

    if not manager.sessions:
        print("No reading sessions available.")
        return

    manager.view_sessions()


# 8. Load Saved Records
def load_records():

    books, sessions = files.load_json()

    if not books and not sessions:
        print("No records loaded.")
        return

    for book in books:
        manager.add_book(book)

    for session in sessions:

        if session not in manager.sessions:
            manager.sessions.append(session)

    print("Saved records loaded successfully.")


# 9. Main Menu
def main():

    while True:

        print("\n======================================")
        print("       READWISE MANAGEMENT SYSTEM")
        print("======================================")

        print("\n--- CO1: PYTHON FUNDAMENTALS ---")
        print("1. View Books")
        print("2. Add Book")
        print("3. Search Book")
        print("4. Update Book Pages")
        print("5. Add Reading Session")
        print("6. View Reading Sessions")
        print("7. View Analytics")
        print("8. Show Comprehensions")
        print("9. View External Books")

        print("\n--- CO2: FILES AND DATA MANAGEMENT ---")
        print("10. Save JSON")
        print("11. Load JSON")
        print("12. Export CSV")
        print("13. Import CSV")
        print("14. Reading Reports")

        print("\n--- CO3: NUMPY AND PANDAS ---")
        print("15. Data Analysis")

        print("\n16. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            show_books()

        elif choice == "2":
            add_book()

        elif choice == "3":
            search_book()

        elif choice == "4":
            update_book()

        elif choice == "5":
            add_reading_session()

        elif choice == "6":
            view_sessions()

        elif choice == "7":
            show_analytics()

        elif choice == "8":
            show_comprehensions(manager.books)

        elif choice == "9":

            print("\n========== EXTERNAL BOOKS ==========")

            for book in get_external_books():
                print(
                    book.title,
                    "-",
                    book.author.name,
                    "-",
                    book.genre.name
                )

        elif choice == "10":

            files.save_json(
                manager.books,
                manager.sessions
            )

        elif choice == "11":
            load_records()

        elif choice == "12":
            files.export_csv(manager.books)

        elif choice == "13":

            imported_books = files.import_csv()

            for book in imported_books:
                manager.add_book(book)

            print("CSV import completed.")

        elif choice == "14":

            generate_report(
                manager.books,
                manager.sessions
            )

        elif choice == "15":

            print("\n========== CO3 DATA ANALYSIS ==========")

            run_co3_analysis(
                manager.books,
                manager.sessions
            )

        elif choice == "16":

            print("\nThank you for using ReadWise!")
            print("Program ended.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
