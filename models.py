from dataclasses import dataclass, field
from datetime import date


@dataclass
class Author:
    name: str


@dataclass(frozen=True)
class Genre:
    name: str


@dataclass
class Book:
    title: str
    author: Author
    genre: Genre
    total_pages: int
    pages_read: int = 0

    def __post_init__(self):
        if self.total_pages <= 0:
            raise ValueError("Total pages must be greater than zero.")

        if self.pages_read < 0 or self.pages_read > self.total_pages:
            raise ValueError("Pages read must be between 0 and total pages.")

    @property
    def is_completed(self):
        return self.pages_read == self.total_pages

    def add_pages(self, pages):
        if pages <= 0:
            raise ValueError("Pages must be greater than zero.")

        if self.pages_read + pages > self.total_pages:
            raise ValueError("Pages read cannot exceed total pages.")

        self.pages_read += pages


@dataclass
class ReadingSession:
    book_title: str
    session_date: date
    pages_read: int

    def __post_init__(self):
        if self.pages_read <= 0:
            raise ValueError("Pages read must be greater than zero.")