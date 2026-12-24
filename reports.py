
from collections import Counter, defaultdict

from analytics import (
    calculate_pages_per_day,
    calculate_reading_streak,
    calculate_genre_preferences,
    calculate_completion_rate
)


def generate_report(books, sessions):

    print("\n========== READING REPORT ==========")

    print("\nPages Per Reading Day:")
    print(calculate_pages_per_day(sessions))

    print("\nReading Streak:")
    print(calculate_reading_streak(sessions), "days")

    print("\nGenre Preferences:")
    print(calculate_genre_preferences(books))

    print("\nCompletion Rate:")
    print(round(calculate_completion_rate(books), 2), "%")

    total_minutes = sum(
        session.duration_minutes for session in sessions
    )

    print("\nTotal Reading Time:")
    print(total_minutes, "minutes")

    monthly_progress = defaultdict(int)

    for session in sessions:
        month = session.session_date.strftime("%Y-%m")
        monthly_progress[month] += session.pages_read

    print("\nMonthly Reading Progress:")

    for month, pages in sorted(monthly_progress.items()):
        print(month, ":", pages, "pages")

    print("\n====================================")
