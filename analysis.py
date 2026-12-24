
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd


# 1. Load saved JSON records into DataFrames

def load_dataframes(books, sessions, filename="readwise.json"):

    path = Path(filename)

    if path.exists():
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        book_records = data.get("books", [])
        session_records = data.get("sessions", [])

    else:
        book_records = [
            {
                "title": b.title,
                "author": b.author.name,
                "genre": b.genre.name,
                "total_pages": b.total_pages,
                "pages_read": b.pages_read,
                "completion_status": b.is_completed
            }
            for b in books
        ]

        session_records = [
            {
                "book_title": s.book_title,
                "session_date": str(s.session_date),
                "pages_read": s.pages_read,
                "duration_minutes": s.duration_minutes
            }
            for s in sessions
        ]

    books_df = pd.DataFrame(book_records)
    sessions_df = pd.DataFrame(session_records)

    return books_df, sessions_df


# 2. Inspect DataFrames

def inspect_data(books_df, sessions_df):

    print("\n--- BOOK DATA ---")
    print(books_df.head())
    print("Shape:", books_df.shape)
    print("Columns:", books_df.columns.tolist())
    print("Data Types:")
    print(books_df.dtypes)
    print("Missing Values:")
    print(books_df.isnull().sum())

    print("\n--- SESSION DATA ---")
    print(sessions_df.head())
    print("Shape:", sessions_df.shape)
    print("Columns:", sessions_df.columns.tolist())
    print("Data Types:")
    print(sessions_df.dtypes)
    print("Missing Values:")
    print(sessions_df.isnull().sum())


# 3. NumPy Analysis

def numpy_analysis(books_df, sessions_df):

    print("\n--- NUMPY ANALYSIS ---")

    pages = pd.to_numeric(
        books_df["pages_read"], errors="coerce"
    ).fillna(0).to_numpy(dtype=float)

    total_pages = pd.to_numeric(
        books_df["total_pages"], errors="coerce"
    ).fillna(0).to_numpy(dtype=float)

    completion = books_df["completion_status"].to_numpy(dtype=bool)

    print("Pages Array:", pages)
    print("Array Shape:", pages.shape)
    print("Array Data Type:", pages.dtype)

    print("Total Pages:", np.sum(pages))
    print("Average Pages:", np.mean(pages) if len(pages) else 0)
    print("Maximum Pages:", np.max(pages) if len(pages) else 0)
    print("Minimum Pages:", np.min(pages) if len(pages) else 0)

    # Broadcasting
    remaining_pages = total_pages - pages
    print("Remaining Pages:", remaining_pages)

    # Vectorized calculation
    completion_percentage = np.divide(
        pages,
        total_pages,
        out=np.zeros_like(pages),
        where=total_pages != 0
    ) * 100

    print("Completion Percentage:", completion_percentage)
    print("Completed Books:", np.sum(completion))


# 4. Clean Data

def clean_data(books_df, sessions_df):

    books_df = books_df.copy()
    sessions_df = sessions_df.copy()

    # Remove duplicate records
    books_df = books_df.drop_duplicates(subset=["title"])

    sessions_df = sessions_df.drop_duplicates(
        subset=[
            "book_title", "session_date",
            "pages_read", "duration_minutes"
        ]
    )

    # Handle missing text values
    books_df["title"] = books_df["title"].fillna("Unknown")
    books_df["author"] = books_df["author"].fillna("Unknown")
    books_df["genre"] = books_df["genre"].fillna("Unknown")

    # Convert numeric data types
    for column in ["total_pages", "pages_read"]:
        books_df[column] = pd.to_numeric(
            books_df[column], errors="coerce"
        ).fillna(0).astype(int)

    for column in ["pages_read", "duration_minutes"]:
        sessions_df[column] = pd.to_numeric(
            sessions_df[column], errors="coerce"
        ).fillna(0).astype(int)

    # Remove invalid book records
    books_df = books_df[
        (books_df["total_pages"] > 0) &
        (books_df["pages_read"] >= 0) &
        (books_df["pages_read"] <= books_df["total_pages"])
    ]

    # Remove invalid sessions
    sessions_df = sessions_df[
        (sessions_df["pages_read"] > 0) &
        (sessions_df["duration_minutes"] >= 0)
    ]

    # Update completion status
    books_df["completion_status"] = (
        books_df["pages_read"] == books_df["total_pages"]
    )

    # Convert dates
    sessions_df["session_date"] = pd.to_datetime(
        sessions_df["session_date"], errors="coerce"
    )

    sessions_df = sessions_df.dropna(subset=["session_date"])

    return books_df, sessions_df


# 5. Pandas Analysis

def pandas_analysis(books_df, sessions_df):

    print("\n--- PANDAS ANALYSIS ---")

    # Pages per day and reading time
    daily = sessions_df.groupby(
        sessions_df["session_date"].dt.date
    ).agg(
        pages_per_day=("pages_read", "sum"),
        reading_time=("duration_minutes", "sum")
    ).reset_index()

    print("\nPages Per Day:")
    print(daily)

    # Reading streak
    dates = sorted(
        sessions_df["session_date"].dt.date.unique()
    )

    longest_streak = 0
    current_streak = 0
    previous_date = None

    for reading_date in dates:

        if previous_date is not None and (
            reading_date - previous_date
        ).days == 1:
            current_streak += 1
        else:
            current_streak = 1

        longest_streak = max(
            longest_streak, current_streak
        )

        previous_date = reading_date

    print("\nLongest Reading Streak:", longest_streak)

    # Genre preferences
    genre_summary = books_df.groupby("genre").agg(
        book_count=("title", "count"),
        completed_books=("completion_status", "sum")
    ).reset_index()

    print("\nGenre Preferences:")
    print(genre_summary)

    # Completion rate
    completion_rate = (
        books_df["completion_status"].mean() * 100
        if len(books_df) else 0
    )

    print("\nCompletion Rate:", round(completion_rate, 2), "%")

    # Monthly progress
    sessions_df = sessions_df.copy()

    sessions_df["month"] = (
        sessions_df["session_date"].dt.to_period("M").astype(str)
    )

    monthly = sessions_df.groupby("month").agg(
        pages_read=("pages_read", "sum"),
        reading_time=("duration_minutes", "sum")
    ).reset_index()

    print("\nMonthly Reading Progress:")
    print(monthly)

    return daily, genre_summary, monthly, longest_streak


# 6. Apply and Map Operations

def apply_map_analysis(books_df):

    print("\n--- APPLY AND MAP ---")

    books_df = books_df.copy()

    # Apply operation
    books_df["remaining_pages"] = books_df.apply(
        lambda row: row["total_pages"] - row["pages_read"],
        axis=1
    )

    # Map operation
    books_df["reading_status"] = books_df[
        "completion_status"
    ].map({
        True: "Completed",
        False: "In Progress"
    })

    print(books_df[
        ["title", "remaining_pages", "reading_status"]
    ])


# 7. Chart-Ready DataFrames

def chart_ready_data(books_df, daily, genre, monthly, streak):

    completion = pd.DataFrame({
        "metric": ["Completion Rate"],
        "value": [
            books_df["completion_status"].mean() * 100
            if len(books_df) else 0
        ]
    })

    streak_df = pd.DataFrame({
        "metric": ["Longest Reading Streak"],
        "value": [streak]
    })

    print("\n--- CHART READY DATA ---")
    print("\nDaily Data:")
    print(daily)

    print("\nGenre Data:")
    print(genre)

    print("\nMonthly Data:")
    print(monthly)

    print("\nCompletion Data:")
    print(completion)

    print("\nReading Streak Data:")
    print(streak_df)

    return daily, genre, monthly, completion, streak_df


# 8. Combine DataFrames

def combine_dataframes(books_df, sessions_df):

    print("\n--- COMBINING DATAFRAMES ---")

    # Concat
    combined = pd.concat(
        [
            books_df[["title", "genre"]],
            books_df[["title", "genre"]]
        ],
        ignore_index=True
    )

    print("\nConcat Result:")
    print(combined.head())

    # Merge
    merged = pd.merge(
        books_df,
        sessions_df,
        left_on="title",
        right_on="book_title",
        how="left"
    )

    print("\nMerge Result:")
    print(merged.head())

    # Join
    session_summary = sessions_df.groupby(
        "book_title"
    )["pages_read"].sum().to_frame("session_pages")

    joined = books_df.set_index("title").join(
        session_summary,
        how="left"
    )

    joined["session_pages"] = joined[
        "session_pages"
    ].fillna(0)

    print("\nJoin Result:")
    print(joined)

    print("\nOriginal Book Count:", len(books_df))
    print("Merged Record Count:", len(merged))
    print("Joined Record Count:", len(joined))

    print("Total Session Pages:",
          sessions_df["pages_read"].sum())

    return combined, merged, joined


# 9. Performance Comparison

def performance_comparison():

    print("\n--- PERFORMANCE COMPARISON ---")

    numbers = np.arange(1, 100001)

    # Python loop
    start = time.perf_counter()

    total = 0

    for number in numbers:
        total += int(number)

    loop_time = time.perf_counter() - start

    # NumPy vectorization
    start = time.perf_counter()

    vector_total = np.sum(numbers)

    vector_time = time.perf_counter() - start

    print("Number of Records:", len(numbers))
    print("Python Loop Total:", total)
    print("NumPy Total:", vector_total)

    print("Python Loop Time:", loop_time)
    print("NumPy Vectorized Time:", vector_time)

    print("Both Results Match:", total == vector_total)


# 10. Run Complete CO3 Analysis

def run_co3_analysis(books, sessions):

    books_df, sessions_df = load_dataframes(
        books, sessions
    )

    inspect_data(books_df, sessions_df)

    books_df, sessions_df = clean_data(
        books_df, sessions_df
    )

    print("\n--- CLEANED DATA ---")
    print(books_df)
    print(sessions_df)

    numpy_analysis(books_df, sessions_df)

    apply_map_analysis(books_df)

    daily, genre, monthly, streak = pandas_analysis(
        books_df, sessions_df
    )

    chart_ready_data(
        books_df, daily, genre, monthly, streak
    )

    combine_dataframes(books_df, sessions_df)

    performance_comparison()
