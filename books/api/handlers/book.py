from books.exceptions import UpdateForbiddenAPIError
from books.api.schemas.book import BookUpdateSchema
from books.api.schemas.book import BooksResponseSchema
from books.authors.author import BookSubmission
from books.api.schemas.book import BookResponseSchema
from typing import cast

from django.contrib.auth.models import User
from django.http import HttpRequest
from ninja import Query, Router
from ninja_jwt.authentication import JWTAuth

from ...authors.author import Author
from ...constants import Status
from ...exceptions import SubmissionForbiddenAPIError
from ..schemas.book import BookSubmissionSchema
from ..schemas.common import PaginationSchema, StatusResponse

router = Router(auth=JWTAuth(), tags=["books"])

@router.get("/")
def get_books(request: HttpRequest, filters: Query[PaginationSchema]) -> BooksResponseSchema:
    """Get all books.
    Any authenticated user can access all the books.

    Args:
        request: The HTTP request
        filters: The filters for the books

    Returns:
        The books
    """
    books = BookSubmission.get_all(limit=filters.limit, offset=filters.offset)
    return BooksResponseSchema.from_app_model(books)

@router.get("/{isbn}")
def get_book_by_isbn(request: HttpRequest, isbn: str) -> BookResponseSchema:
    """Get a book by ISBN.
    Any authenticated user can access a book by ISBN.

    Args:
        request: The HTTP request
        author_email: The email of the author
        isbn: The ISBN of the book

    Returns:
        The book
    """
    book = BookSubmission.load_by_isbn(isbn)

    return BookResponseSchema.from_app_model(book)

@router.patch("/{isbn}")
def update_book(request: HttpRequest, isbn: str, payload: BookUpdateSchema) -> BookResponseSchema:
    """Update a book by ISBN.
    Any authenticated user can update a book by ISBN.

    Args:
        request: The HTTP request
        isbn: The ISBN of the book
        payload: The payload for the book
    """
    user = cast(User, request.user)
    author = Author.load_by_user(user)
    book = BookSubmission.load_by_isbn(isbn)

    if book.author.email != author.email:
        raise UpdateForbiddenAPIError()

    book.update(fields=payload.to_dict())

    return BookResponseSchema.from_app_model(book)