from ..models.category import Category as CategoryModel


def get_all_categories(limit: int = 100, offset: int = 0) -> list[CategoryModel]:
    """Get all categories.

    Args:
        limit: The limit of the categories
        offset: The offset of the categories

    Returns:
        The categories
    """
    return list(CategoryModel.objects.all()[offset : offset + limit])


def get_category_count() -> int:
    """Get the count of categories.

    Returns:
        The count of categories
    """
    return CategoryModel.objects.count()
