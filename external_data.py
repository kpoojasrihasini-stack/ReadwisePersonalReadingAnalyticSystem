from models import Author, Genre, Book


def get_external_books():
    external_data = [
        {
            "title": "Artificial Intelligence",
            "author": "Andrew",
            "genre": "Technology",
            "total_pages": 250
        },
        {
            "title": "Cloud Computing",
            "author": "Michael",
            "genre": "Technology",
            "total_pages": 200
        }
    ]

    books = []

    for item in external_data:
        book = Book(
            title=item["title"],
            author=Author(item["author"]),
            genre=Genre(item["genre"]),
            total_pages=item["total_pages"]
        )

        books.append(book)

    return books


def java_record_to_book(record):
    return Book(
        title=record["title"],
        author=Author(record["author"]),
        genre=Genre(record["genre"]),
        total_pages=int(record["total_pages"]),
        pages_read=int(record.get("pages_read", 0))
    )