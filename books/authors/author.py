from books.exceptions import BookNotFoundAPIError
from datetime import date

from django.contrib.auth.models import User
from pydantic import BaseModel, ConfigDict, EmailStr
from wagtail.images.models import Image

from books.exceptions import MissingCategoriesAPIError

from ..exceptions import AuthorNotFoundAPIError, DuplicateRegistrationAPIError
from ..models.author import Author as AuthorModel
from ..models.book import Book as BookModel
from ..models.category import Category
from ..queries.author import get_author_by_email, get_author_by_user, get_author_request_by_email, store_author_request
from ..queries.book import get_categories_by_slugs, store_book, get_book_by_isbn, get_all_books, update_book


class AuthorRegistrationRequest(BaseModel):
    name: str
    bio: str
    image: Image
    date_of_birth: date
    email: EmailStr

    model_config = ConfigDict(arbitrary_types_allowed=True)

    def _validate_unique(self) -> None:
        """Validate that the author request is unique."""
        if get_author_request_by_email(self.email):
            raise DuplicateRegistrationAPIError(self.email)

    def store(self) -> None:
        """Store the author request."""
        self._validate_unique()
        store_author_request(
            name=self.name,
            bio=self.bio,
            image=self.image,
            date_of_birth=self.date_of_birth,
            email=self.email,
        )


class BookSubmission(BaseModel):
    title: str
    isbn: str
    image: Image
    categories: list[str]
    author: Author

    model_config = ConfigDict(arbitrary_types_allowed=True)

    def _resolve_categories(self) -> list[Category]:
        """Resolve the categories from the category names."""
        missing_categories: list[str] = []
        resolved_categories = get_categories_by_slugs(self.categories)
        resolved_slugs = [category.category_slug for category in resolved_categories]
        for category in self.categories:
            if category not in resolved_slugs:
                missing_categories.append(category)

        if missing_categories:
            raise MissingCategoriesAPIError(missing_categories)

        return resolved_categories

    @classmethod
    def from_database_record(cls, record: BookModel) -> BookSubmission:
        """Create a BookSubmission instance from a database record.

        Args:
            record: The database record

        Returns:
            A BookSubmission instance
        """
        return cls(
            title=record.title,
            isbn=record.isbn,
            image=record.image,
            categories=[category.category_slug for category in record.categories.all()],
            author=Author.from_database_record(record.book_author),
        )

    def store(self) -> None:
        """Store the book submission.

        Returns:
            None
        """
        resolved_categories = self._resolve_categories()
        store_book(
            title=self.title,
            isbn=self.isbn,
            image=self.image,
            categories=resolved_categories,
            author=self.author.get_database_record(),
        )

    def update(self, fields: dict) -> None:
        """Update the book submission."""
        if fields.get("title"):
            self.title = fields["title"]
        if fields.get("image"):
            self.image = Image(file=fields["image"])
        if fields.get("categories"):
            self.categories = fields["categories"]

        resolved_categories = self._resolve_categories()

        update_book(
            isbn=self.isbn,
            title=self.title,
            image=self.image,
            categories=resolved_categories,
        )

    @classmethod
    def load_by_isbn(cls, isbn: str) -> BookSubmission:
        """Load a BookSubmission instance from an ISBN."""
        book = get_book_by_isbn(isbn)
        if not book:
            raise BookNotFoundAPIError(isbn)
        return cls.from_database_record(book)

    @classmethod
    def get_all(cls, limit: int, offset: int) -> list[BookSubmission]:
        """Get all books."""
        books = get_all_books(limit=limit, offset=offset)
        return [cls.from_database_record(book) for book in books]

class Author(BaseModel):
    name: str
    bio: str
    image: str | None
    date_of_birth: date
    email: EmailStr

    _database_record: AuthorModel | None = None

    def get_database_record(self) -> AuthorModel:
        """Get the database record for the author."""
        if self._database_record:
            return self._database_record

        record = get_author_by_email(self.email)
        if record is None:
            raise AuthorNotFoundAPIError(self.email)
        self._database_record = record
            
        return self._database_record

    @classmethod
    def from_database_record(cls, record: AuthorModel) -> Author:
        """Create an Author instance from a database record.

        Args:
            record: The database record

        Returns:
            An Author instance
        """
        return cls(
            name=record.name,
            bio=record.bio,
            image=record.image.filename if record.image else None,
            date_of_birth=record.date_of_birth,
            email=record.user.email,
            _database_record=record,
        )

    @classmethod
    def load_by_user(cls, user: User) -> Author:
        """Load an Author instance from a user."""
        author = get_author_by_user(user)
        if author is None:
            raise AuthorNotFoundAPIError(user.email)
        return Author.from_database_record(author)

    def submit_book(self, book: BookSubmission) -> None:
        """Submit a book to the author."""
        book.store()
