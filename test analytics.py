import unittest
from datetime import date, timedelta

from models import Author, Genre, Book, ReadingSession

from analytics import (
    calculate_pages_per_day,
    calculate_reading_streak,
    calculate_genre_preferences,
    calculate_completion_rate
)


class TestAnalytics(unittest.TestCase):

    def setUp(self):
        self.books = [
            Book("Python Basics", Author("John"), Genre("Programming"), 100, 100),
            Book("Java Guide", Author("David"), Genre("Programming"), 200, 100),
            Book("Story Book", Author("Sam"), Genre("Fiction"), 150, 150)
        ]

        today = date.today()

        self.sessions = [
            ReadingSession("Python Basics", today, 20),
            ReadingSession("Java Guide", today - timedelta(days=1), 30),
            ReadingSession("Story Book", today - timedelta(days=2), 40)
        ]

    def test_pages_per_day(self):
        result = calculate_pages_per_day(self.sessions)
        self.assertAlmostEqual(result, 30)

    def test_reading_streak(self):
        result = calculate_reading_streak(self.sessions)
        self.assertEqual(result, 3)

    def test_genre_preferences(self):
        result = calculate_genre_preferences(self.books)

        self.assertEqual(result["Programming"], 2)
        self.assertEqual(result["Fiction"], 1)

    def test_completion_rate(self):
        result = calculate_completion_rate(self.books)
        self.assertAlmostEqual(result, 200 / 3)

    def test_empty_sessions(self):
        self.assertEqual(calculate_pages_per_day([]), 0)

    def test_empty_books(self):
        self.assertEqual(calculate_completion_rate([]), 0)


if __name__ == "__main__":
    unittest.main()