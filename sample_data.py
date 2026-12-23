from datetime import date, timedelta

from models import Author, Genre, Book, ReadingSession


def get_sample_books():
    books = [
        Book("Python Programming", Author("John"), Genre("Programming"), 300, 150),
        Book("Java Basics", Author("David"), Genre("Programming"), 250, 250),
        Book("The Mystery", Author("Sam"), Genre("Fiction"), 200, 100)
    ]

    return books


def get_sample_sessions():
    today = date.today()

    sessions = [
        ReadingSession("Python Programming", today, 25),
        ReadingSession("Java Basics", today - timedelta(days=1), 30),
        ReadingSession("The Mystery", today - timedelta(days=2), 20)
    ]

    return sessions


def show_comprehensions(books):
    completed_books = [
        book.title for book in books if book.is_completed
    ]

    book_pages = {
        book.title: book.pages_read for book in books
    }

    book_titles = (
        book.title for book in books
    )

    print("\nCompleted Books:", completed_books)
    print("Book Pages:", book_pages)
    print("All Book Titles:")

    for title in book_titles:
        print(title)