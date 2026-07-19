from datetime import date
from django.contrib.auth.models import User
from wagtail.images.models import Image

from ..models.author import Author, AuthorRequest


def get_author_request_by_email(email: str) -> AuthorRequest | None:
    return AuthorRequest.objects.filter(email=email).first()


def store_author_request(name: str, bio: str, image: Image, date_of_birth: date, email: str) -> None:
    AuthorRequest.objects.create(name=name, bio=bio, image=image, date_of_birth=date_of_birth, email=email)


def get_author_by_user(user: User) -> Author | None:
    return Author.objects.filter(user=user).first()


def get_author_by_email(email: str) -> Author | None:
    return Author.objects.filter(user__email=email).first()
