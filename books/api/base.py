from django.http import HttpRequest, HttpResponse
from ninja.responses import Response
from ninja_extra import NinjaExtraAPI
from ninja_jwt.controller import NinjaJWTDefaultController

from ..exceptions import APIError, BadRequestAPIError, ConflictAPIError, ForbiddenAPIError, NotFoundAPIError
from .handlers.author import router as author_router
from .handlers.book import router as book_router
from .handlers.category import router as category_router

api = NinjaExtraAPI()

api.register_controllers(NinjaJWTDefaultController)
api.add_router("/authors", author_router)
api.add_router("/books", book_router)
api.add_router("/categories", category_router)


def exception_handler(request: HttpRequest, exc) -> HttpResponse:
    mapping = {
        BadRequestAPIError: 400,
        ForbiddenAPIError: 403,
        NotFoundAPIError: 404,
        ConflictAPIError: 409,
        APIError: 500,
    }
    for type, status_code in mapping.items():
        if isinstance(exc, type):
            return Response(status=status_code, data={"detail": exc.message})

    return Response(status_code=500, data={"detail": "Internal server error"})


api.add_exception_handler(APIError, exception_handler)
