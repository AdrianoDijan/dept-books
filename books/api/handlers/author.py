from books.exceptions import SubmissionForbiddenAPIError
from books.authors.author import Author
from django.contrib.auth.models import User
from books.api.schemas.book import BookSubmissionSchema
from django.http import HttpRequest
from ninja import Router
from typing import cast

from ...constants import Status
from ..schemas.author import AuthorRequestSchema
from ..schemas.common import StatusResponse

router = Router(tags=["signup"])


@router.post("/")
def register_author(request: HttpRequest, payload: AuthorRequestSchema) -> StatusResponse:
    registration_request = payload.to_app_model()

    registration_request.store()

    return StatusResponse(status=Status.SUCCESS)


@router.post("/{author_email}/books")
def submit_book(request: HttpRequest, author_email: str, payload: BookSubmissionSchema) -> StatusResponse:
    user = cast(User, request.user)
    author = Author.load_by_user(user)

    if author_email != author.email:
        raise SubmissionForbiddenAPIError()

    book_submission = payload.to_app_model(author=author)

    book_submission.store()

    return StatusResponse(status=Status.SUCCESS)
