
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


manager = DataManager()
files = FileManager()

manager.books = get_sample_books()
manager.sessions = get_sample_sessions()


def show_books():
    print("\n--- My Books ---")

    for book in manager.books:
        print(
            book.title,
            "|", book.author.name,
            "|", book.genre.name,
            "|", book.pages_read,
            "/", book.total_pages
        )


def show_analytics():
    print("\n--- Reading Analytics ---")

    print(
        "Average Pages Per Day:",
        calculate_pages_per_day(manager.sessions)
    )

    print(
        "Longest Reading Streak:",
        calculate_reading_streak(manager.sessions)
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


def main():

    while True:

        print("\n========== READWISE ==========")
        print("1. View Books")
        print("2. Add Book")
        print("3. Search Book")
        print("4. Update Book Pages")
        print("5. Add Reading Session")
        print("6. View Reading Sessions")
        print("7. View Analytics")
        print("8. Show Comprehensions")
        print("9. View External Books")
        print("10. Save JSON")
        print("11. Load JSON")
        print("12. Export CSV")
        print("13. Import CSV")
        print("14. Reading Reports")
        print("15. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_books()

        elif choice == "2":
            title = input("Book title: ")
            author = input("Author name: ")
            genre = input("Genre: ")
            total = int(input("Total pages: "))

            book = Book(
                title,
                Author(author),
                Genre(genre),
                total
            )

            if manager.add_book(book):
                print("Book added successfully.")

        elif choice == "3":
            title = input("Enter book title: ")
            book = manager.search_book(title)

            if book:
                print("Book found:", book.title)
            else:
                print("Book not found.")

        elif choice == "4":
            title = input("Book title: ")
            pages = int(input("Additional pages read: "))

            if manager.update_book(title, pages):
                print("Book updated successfully.")
            else:
                print("Book not found.")

        elif choice == "5":
            title = input("Book title: ")
            pages = int(input("Pages read: "))
            minutes = int(input("Reading time in minutes: "))

            session = ReadingSession(
                title,
                date.today(),
                pages,
                minutes
            )

            if manager.add_session(session):
                print("Reading session added.")

        elif choice == "6":
            manager.view_sessions()

        elif choice == "7":
            show_analytics()

        elif choice == "8":
            show_comprehensions(manager.books)

        elif choice == "9":
            print("\n--- External Books ---")

            for book in get_external_books():
                print(book.title, "-", book.author.name)

        elif choice == "10":
            files.save_json(
                manager.books,
                manager.sessions
            )

        elif choice == "11":
            books, sessions = files.load_json()

            for book in books:
                manager.add_book(book)

            for session in sessions:
                if session not in manager.sessions:
                    manager.sessions.append(session)

            print("Records loaded successfully.")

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
            print("Thank you for using ReadWise!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
