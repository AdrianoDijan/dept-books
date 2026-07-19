from wagtail.images.models import Image

from ..models.author import Author
from ..models.book import Book
from ..models.category import Category


def store_book(
    title: str,
    isbn: str,
    image: Image,
    categories: list[Category],
    author: Author,
) -> Book:
    """Store a book in the database.

    Args:
        title: The title of the book
        isbn: The ISBN of the book
        image: The image of the book
        categories: The categories of the book
        author: The author of the book

    Returns:
        The stored book
    """
    image.save()
    instance = Book.objects.create(
        title=title,
        isbn=isbn,
        image=image,
        book_author=author,
    )
    instance.categories.set(categories)

    return instance


def get_categories_by_slugs(slugs: list[str]) -> list[Category]:
    """Get categories by slugs.

    Args:
        slugs: The slugs of the categories

    Returns:
        The categories
    """
    return list(Category.objects.filter(category_slug__in=slugs).all())

def get_book_by_isbn(isbn: str) -> Book | None:
    """Get a book by ISBN.

    Args:
        isbn: The ISBN of the book

    Returns:
        The book
    """
    return Book.objects.filter(isbn=isbn).first()

def get_all_books(limit: int, offset: int) -> list[Book]:
    """Get all books.

    Args:
        limit: The limit of the books
        offset: The offset of the books

    Returns:
        The books
    """
    return list(Book.objects.all()[offset:offset+limit])

def update_book(isbn: str, title: str | None = None, image: Image | None = None, categories: list[Category] | None = None) -> None:
    """Update a book.

    Args:
        book: The book to update
        fields: The fields to update
    """
    if not (book := get_book_by_isbn(isbn)):
        return None

    if title:
        book.title = title
    if image:
        book.image = image
    if categories:
        book.categories.set(categories)
        
    book.save()