from datetime import date
from datauri import DataURI
from django.core.files.images import ImageFile
from ninja import Schema
from pydantic import EmailStr, Field
from wagtail.images.models import Image

from ...authors.author import AuthorRegistrationRequest
from ...utils import get_image_file


class AuthorRequestSchema(Schema):
    name: str
    bio: str
    image: DataURI = Field(
        description="The image of the author",
        examples=[
            "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAgAAAAIAQMAAAD+wSzIAAAABlBMVEX///+/v7+jQ3Y5AAAADklEQVQI12P4AIX8EAgALgAD/aNpbtEAAAAASUVORK5CYII="
        ],
    )
    date_of_birth: date
    email: EmailStr

    def _get_image_file(self) -> ImageFile:
        return get_image_file(self.image)

    def to_app_model(self) -> AuthorRegistrationRequest:
        return AuthorRegistrationRequest(
            name=self.name,
            bio=self.bio,
            image=Image.objects.create(file=self._get_image_file()),
            date_of_birth=self.date_of_birth,
            email=self.email,
        )
