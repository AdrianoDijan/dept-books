from ninja import Schema

from ...models.category import Category as CategoryModel


class Category(Schema):
    name: str
    slug: str

    @classmethod
    def from_model(cls, model: CategoryModel) -> Category:
        return cls(name=model.name, slug=model.category_slug)


class CategoriesResponseSchema(Schema):
    categories: list[Category]

    @classmethod
    def from_models(cls, models: list[CategoryModel], total: int) -> CategoriesResponseSchema:
        return cls(categories=[Category.from_model(model) for model in models])
