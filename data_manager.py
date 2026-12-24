
from models import Author, Genre, Book, ReadingSession


class DataManager:

    def __init__(self):
        self.books = []
        self.authors = {}
        self.genres = {}
        self.sessions = []

    # Add book
    def add_book(self, book):
        if self.search_book(book.title):
            print("Book already exists.")
            return False

        self.books.append(book)
        self.authors[book.author.name] = book.author
        self.genres[book.genre.name] = book.genre

        return True

    # View books
    def view_books(self):
        for book in self.books:
            print(book.title, book.author.name,
                  book.genre.name, book.pages_read,
                  "/", book.total_pages)

    # Search book
    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book

        return None

    # Update book
    def update_book(self, title, pages):
        book = self.search_book(title)

        if book:
            book.add_pages(pages)
            return True

        return False

    # Add reading session
    def add_session(self, session):
        if not self.search_book(session.book_title):
            print("Book not found.")
            return False

        self.sessions.append(session)

        book = self.search_book(session.book_title)
        book.add_pages(session.pages_read)

        return True

    # View reading sessions
    def view_sessions(self):
        for session in self.sessions:
            print(
                session.book_title,
                session.session_date,
                session.pages_read,
                session.duration_minutes
            )
