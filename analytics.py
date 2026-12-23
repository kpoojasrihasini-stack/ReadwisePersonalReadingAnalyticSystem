from collections import Counter
from datetime import timedelta


def calculate_pages_per_day(sessions, days=None):
    if not sessions:
        return 0

    total_pages = sum(session.pages_read for session in sessions)

    reading_days = len(set(
        session.session_date for session in sessions
    ))

    if days is not None:
        if days <= 0:
            raise ValueError("Days must be greater than zero.")

        return total_pages / days

    return total_pages / reading_days if reading_days else 0


def calculate_reading_streak(sessions):
    if not sessions:
        return 0

    reading_dates = sorted(set(
        session.session_date for session in sessions
    ))

    longest_streak = 1
    current_streak = 1

    for i in range(1, len(reading_dates)):
        difference = reading_dates[i] - reading_dates[i - 1]

        if difference == timedelta(days=1):
            current_streak += 1
            longest_streak = max(longest_streak, current_streak)
        else:
            current_streak = 1

    return longest_streak


def calculate_genre_preferences(books):
    if not books:
        return {}

    genre_count = Counter(
        book.genre.name for book in books
    )

    return dict(genre_count.most_common())


def calculate_completion_rate(books):
    if not books:
        return 0

    completed_books = sum(
        1 for book in books if book.is_completed
    )

    return (completed_books / len(books)) * 100