from datetime import date
from models import Author, Genre, Book, ReadingSession


def get_text(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Please enter a value.")


def get_integer(prompt, minimum=1):
    while True:
        try:
            value = int(input(prompt))

            if value >= minimum:
                return value

            print(f"Enter a number greater than or equal to {minimum}.")

        except ValueError:
            print("Please enter a valid number.")


def create_book():
    print("\n--- Add a New Book ---")

    title = get_text("Enter book title: ")
    author_name = get_text("Enter author name: ")
    genre_name = get_text("Enter genre: ")
    total_pages = get_integer("Enter total pages: ")

    return Book(
        title=title,
        author=Author(author_name),
        genre=Genre(genre_name),
        total_pages=total_pages
    )


def create_reading_session():
    print("\n--- Add Reading Session ---")

    book_title = get_text("Enter book title: ")
    pages = get_integer("Enter pages read: ")

    session_date = date.today()

    return ReadingSession(
        book_title=book_title,
        session_date=session_date,
        pages_read=pages
    )