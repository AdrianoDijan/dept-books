from datauri import DataURI
from django.core.files.images import ImageFile
from ninja import Schema
from pydantic import Field
from wagtail.images.models import Image

from ...authors.author import Author, BookSubmission
from ...utils import get_image_file


class BookSubmissionSchema(Schema):
    title: str
    isbn: str
    image: DataURI = Field(
        description="The image of the author",
        examples=[
            "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAgAAAAIAQMAAAD+wSzIAAAABlBMVEX///+/v7+jQ3Y5AAAADklEQVQI12P4AIX8EAgALgAD/aNpbtEAAAAASUVORK5CYII="
        ],
    )
    categories: list[str]

    def _get_image_file(self) -> ImageFile:
        return get_image_file(self.image)

    def to_app_model(self, author: Author) -> BookSubmission:
        return BookSubmission(
            title=self.title,
            isbn=self.isbn,
            image=Image(file=self._get_image_file()),
            categories=self.categories,
            author=author,
        )


class BookResponseSchema(Schema):
    title: str
    isbn: str
    image: str
    categories: list[str]
    author: Author

    @classmethod
    def from_app_model(cls, app_model: BookSubmission) -> BookResponseSchema:
        return cls(
            title=app_model.title,
            isbn=app_model.isbn,
            image=app_model.image.file,
            categories=app_model.categories,
            author=app_model.author,
        )


class BooksResponseSchema(Schema):
    books: list[BookResponseSchema]
    count: int

    @classmethod
    def from_app_model(cls, app_model: list[BookSubmission]) -> BooksResponseSchema:
        return cls(
            books=[BookResponseSchema.from_app_model(book) for book in app_model],
            count=len(app_model),
        )

class BookUpdateSchema(Schema):
    title: str | None = None
    image: DataURI | None = Field(
        default=None,
        description="The image of the author",
        examples=[
            "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAgAAAAIAQMAAAD+wSzIAAAABlBMVEX///+/v7+jQ3Y5AAAADklEQVQI12P4AIX8EAgALgAD/aNpbtEAAAAASUVORK5CYII="
        ],
    )
    categories: list[str] | None = None

    def get_image_file(self) -> ImageFile:
        return get_image_file(self.image)

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "image": self.get_image_file() if self.image else None,
            "categories": self.categories,
        }