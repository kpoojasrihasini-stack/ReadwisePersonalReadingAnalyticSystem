
from dataclasses import dataclass
from datetime import datetime


# Lambda function
calculate_progress = lambda pages_read, total_pages: (pages_read / total_pages) * 100


# Dataclass
@dataclass
class Book:
    book_id: str
    title: str
    author: str
    genre: str
    total_pages: int
    pages_read: int
    reading_date: str
    progress: float
    status: str


# Function to accept valid positive numbers
def get_number(message, minimum=0):

    while True:
        try:
            number = int(input(message))

            if number < minimum:
                print(f"Enter a number greater than or equal to {minimum}.")
            else:
                return number

        except ValueError:
            print("Invalid input! Enter a valid number.")


# Function to validate date
def get_date():

    while True:
        reading_date = input("Enter Date (DD-MM-YYYY): ")

        try:
            datetime.strptime(reading_date, "%d-%m-%Y")
            return reading_date

        except ValueError:
            print("Invalid date format!")


# Function to calculate reading status
def get_status(pages_read, total_pages):

    if pages_read == total_pages:
        return "Completed"
    elif pages_read > 0:
        return "Reading"
    else:
        return "Not Started"


# Function to add a book
def add_book(books):

    print("\n--- ADD BOOK DETAILS ---")

    book_id = input("Enter Book ID: ").strip()

    if not book_id:
        print("Book ID cannot be empty.")
        return

    # Check duplicate ID
    for book in books:
        if book.book_id == book_id:
            print("Book ID already exists!")
            return

    title = input("Enter Book Title: ").strip()

    if not title:
        print("Book title cannot be empty.")
        return

    author = input("Enter Author Name: ").strip()

    if not author:
        print("Author name cannot be empty.")
        return

    genre = input("Enter Book Genre: ").strip()

    if not genre:
        print("Genre cannot be empty.")
        return

    total_pages = get_number("Enter Total Pages: ", 1)

    while True:
        pages_read = get_number("Enter Pages Read: ")

        if pages_read <= total_pages:
            break

        print("Pages read cannot exceed total pages.")

    reading_date = get_date()

    progress = calculate_progress(pages_read, total_pages)

    status = get_status(pages_read, total_pages)

    book = Book(
        book_id,
        title,
        author,
        genre,
        total_pages,
        pages_read,
        reading_date,
        progress,
        status
    )

    books.append(book)

    print("\nBook record added successfully!")


# Function to display one book
def display_book(book):

    print("\nBook ID:", book.book_id)
    print("Book Title:", book.title)
    print("Author:", book.author)
    print("Genre:", book.genre)
    print("Total Pages:", book.total_pages)
    print("Pages Read:", book.pages_read)
    print("Reading Date:", book.reading_date)
    print("Reading Progress:", round(book.progress, 2), "%")
    print("Reading Status:", book.status)

    print("-" * 50)


# Function to view all books
def view_books(books):

    print("\n--- ALL BOOK RECORDS ---")

    if not books:
        print("No book records available.")
        return

    for book in books:
        display_book(book)


# Function to search book
def search_book(books):

    book_id = input("\nEnter Book ID to search: ").strip()

    for book in books:

        if book.book_id == book_id:
            print("\nBook Found!")
            display_book(book)
            return

    print("Book record not found.")


# Function to update book details
def update_book(books):

    book_id = input("\nEnter Book ID to update: ").strip()

    for book in books:

        if book.book_id == book_id:

            print("\nBook Found!")

            book.title = input("Enter New Book Title: ").strip() or book.title

            book.author = input("Enter New Author Name: ").strip() or book.author

            book.genre = input("Enter New Genre: ").strip() or book.genre

            book.total_pages = get_number(
                "Enter New Total Pages: ",
                max(1, book.pages_read)
            )

            while True:
                pages_read = get_number("Enter Updated Pages Read: ")

                if pages_read <= book.total_pages:
                    book.pages_read = pages_read
                    break

                print("Pages read cannot exceed total pages.")

            book.reading_date = get_date()

            book.progress = calculate_progress(
                book.pages_read,
                book.total_pages
            )

            book.status = get_status(
                book.pages_read,
                book.total_pages
            )

            print("\nBook record updated successfully!")
            return

    print("Book record not found.")


# Function to delete book
def delete_book(books):

    book_id = input("\nEnter Book ID to delete: ").strip()

    for book in books:

        if book.book_id == book_id:

            books.remove(book)

            print("Book record deleted successfully!")
            return

    print("Book record not found.")


# Function to display reading analytics
def reading_analytics(books):

    if not books:
        print("No book records available.")
        return

    total_books = len(books)

    total_pages = sum(book.total_pages for book in books)

    pages_read = sum(book.pages_read for book in books)

    remaining_pages = total_pages - pages_read

    average_progress = sum(
        book.progress for book in books
    ) / total_books

    highest_book = max(
        books,
        key=lambda book: book.progress
    )

    print("\n--- READING ANALYTICS ---")

    print("Total Books:", total_books)
    print("Total Pages:", total_pages)
    print("Total Pages Read:", pages_read)
    print("Remaining Pages:", remaining_pages)

    print("Average Reading Progress:",
          round(average_progress, 2), "%")

    print("\nBook with Highest Reading Progress:")
    print("Title:", highest_book.title)
    print("Progress:", round(highest_book.progress, 2), "%")


# Function to display completed books
def completed_books(books):

    result = [
        book.title
        for book in books
        if book.status == "Completed"
    ]

    print("\n--- COMPLETED BOOKS ---")

    if result:
        for title in result:
            print(title)
    else:
        print("No completed books found.")


# Function to display currently reading books
def currently_reading(books):

    result = [
        book.title
        for book in books
        if book.status == "Reading"
    ]

    print("\n--- CURRENTLY READING BOOKS ---")

    if result:
        for title in result:
            print(title)
    else:
        print("No books currently being read.")


# Function to display genre summary
def genre_summary(books):

    if not books:
        print("No book records available.")
        return

    genres = {}

    for book in books:

        if book.genre in genres:
            genres[book.genre] += 1
        else:
            genres[book.genre] = 1

    print("\n--- GENRE SUMMARY ---")

    for genre, count in genres.items():
        print(genre, ":", count, "books")


# Main function
def main():

    books = []

    while True:

        print("\n" + "=" * 55)
        print("                  READWISE")
        print("          Personal Reading Analytics System")
        print("=" * 55)

        print("1. Add Book Details")
        print("2. View All Books")
        print("3. Search Book by ID")
        print("4. Update Book Details")
        print("5. Delete Book Record")
        print("6. Display Reading Analytics")
        print("7. Display Completed Books")
        print("8. Display Currently Reading Books")
        print("9. Display Genre Summary")
        print("10. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_book(books)

        elif choice == "2":
            view_books(books)

        elif choice == "3":
            search_book(books)

        elif choice == "4":
            update_book(books)

        elif choice == "5":
            delete_book(books)

        elif choice == "6":
            reading_analytics(books)

        elif choice == "7":
            completed_books(books)

        elif choice == "8":
            currently_reading(books)

        elif choice == "9":
            genre_summary(books)

        elif choice == "10":
            print("\nThank you for using ReadWise!")
            break

        else:
            print("Invalid choice! Please select 1 to 10.")


# Program execution
if __name__ == "__main__":
    main()
