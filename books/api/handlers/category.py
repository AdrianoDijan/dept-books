from django.http import HttpRequest
from ninja import Query, Router
from ninja_jwt.authentication import JWTAuth

from books.api.schemas.common import PaginationSchema

from ...queries.category import get_all_categories, get_category_count
from ..schemas.category import CategoriesResponseSchema

router = Router(auth=JWTAuth(), tags=["categories"])


@router.get("/")
def get_categories(request: HttpRequest, filters: Query[PaginationSchema]) -> CategoriesResponseSchema:
    categories = get_all_categories(limit=filters.limit, offset=filters.offset)
    count = get_category_count()

    return CategoriesResponseSchema.from_models(categories, count)
