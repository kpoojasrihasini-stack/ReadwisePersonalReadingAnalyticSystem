from input_handler import create_book, create_reading_session

from sample_data import get_sample_books, get_sample_sessions, show_comprehensions

from external_data import get_external_books

from analytics import (
    calculate_pages_per_day,
    calculate_reading_streak,
    calculate_genre_preferences,
    calculate_completion_rate
)

books = get_sample_books()
sessions = get_sample_sessions()


def show_books():
    print("\n--- My Books ---")

    for book in books:
        print(
            f"{book.title} | {book.author.name} | "
            f"{book.genre.name} | "
            f"{book.pages_read}/{book.total_pages} pages"
        )


def show_analytics():
    print("\n--- Reading Analytics ---")

    print(
        "Average Pages Per Reading Day:",
        calculate_pages_per_day(sessions)
    )

    print(
        "Longest Reading Streak:",
        calculate_reading_streak(sessions),
        "days"
    )

    print(
        "Genre Preferences:",
        calculate_genre_preferences(books)
    )

    print(
        "Completion Rate:",
        round(calculate_completion_rate(books), 2),
        "%"
    )


def main():
    while True:
        print("\n========== READWISE ==========")
        print("1. View Books")
        print("2. Add Book")
        print("3. Add Reading Session")
        print("4. View Analytics")
        print("5. Show Comprehensions")
        print("6. View External Books")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_books()

        elif choice == "2":
            books.append(create_book())
            print("Book added successfully!")

        elif choice == "3":
            session = create_reading_session()
            sessions.append(session)

            matching_book = next(
                (book for book in books
                 if book.title.lower() == session.book_title.lower()),
                None
            )

            if matching_book:
                matching_book.add_pages(session.pages_read)

            print("Reading session added successfully!")

        elif choice == "4":
            show_analytics()

        elif choice == "5":
            show_comprehensions(books)

        elif choice == "6":
            print("\n--- External Books ---")

            for book in get_external_books():
                print(book.title, "-", book.author.name)

        elif choice == "7":
            print("Thank you for using ReadWise!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()