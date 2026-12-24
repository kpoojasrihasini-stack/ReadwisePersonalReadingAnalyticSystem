
import json
import csv
from pathlib import Path
from datetime import date

from models import Author, Genre, Book, ReadingSession


class FileManager:

    def __init__(self, filename="readwise.json"):
        self.filename = Path(filename)

    # Save records using JSON
    def save_json(self, books, sessions):
        data = {
            "books": [
                {
                    "title": book.title,
                    "author": book.author.name,
                    "genre": book.genre.name,
                    "total_pages": book.total_pages,
                    "pages_read": book.pages_read,
                    "completion_status": book.is_completed
                }
                for book in books
            ],

            "sessions": [
                {
                    "book_title": session.book_title,
                    "session_date": session.session_date.isoformat(),
                    "pages_read": session.pages_read,
                    "duration_minutes": session.duration_minutes
                }
                for session in sessions
            ]
        }

        with self.filename.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print("JSON records saved successfully.")

    # Load JSON records
    def load_json(self):
        if not self.filename.exists():
            print("File not found.")
            return [], []

        with self.filename.open("r", encoding="utf-8") as file:
            data = json.load(file)

        books = []

        for item in data.get("books", []):
            book = Book(
                item["title"],
                Author(item["author"]),
                Genre(item["genre"]),
                item["total_pages"],
                item["pages_read"]
            )

            books.append(book)

        sessions = []

        for item in data.get("sessions", []):
            session = ReadingSession(
                item["book_title"],
                date.fromisoformat(item["session_date"]),
                item["pages_read"],
                item.get("duration_minutes", 0)
            )

            sessions.append(session)

        return books, sessions

    # Export books to CSV
    def export_csv(self, books):
        with open(
            "books.csv", "w", newline="", encoding="utf-8"
        ) as file:

            fields = [
                "title", "author", "genre",
                "total_pages", "pages_read",
                "completion_status"
            ]

            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for book in books:
                writer.writerow({
                    "title": book.title,
                    "author": book.author.name,
                    "genre": book.genre.name,
                    "total_pages": book.total_pages,
                    "pages_read": book.pages_read,
                    "completion_status": book.is_completed
                })

        print("CSV file exported successfully.")

    # Import books from CSV
    def import_csv(self, filename="books.csv"):
        path = Path(filename)

        if not path.exists():
            print("CSV file not found.")
            return []

        imported_books = []
        existing_titles = set()

        with path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                title = row["title"].strip()

                if title.lower() in existing_titles:
                    continue

                book = Book(
                    title,
                    Author(row["author"]),
                    Genre(row["genre"]),
                    int(row["total_pages"]),
                    int(row["pages_read"])
                )

                imported_books.append(book)
                existing_titles.add(title.lower())

        return imported_books
