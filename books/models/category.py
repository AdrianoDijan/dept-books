from django.db import models
from wagtail.admin.panels import FieldPanel
from wagtail.snippets.models import register_snippet


@register_snippet
class Category(models.Model):
    name = models.CharField(max_length=255)
    category_slug = models.SlugField(unique=True)

    panels = [
        FieldPanel("name"),
        FieldPanel("category_slug"),
    ]

    def __str__(self) -> str:
        return self.name
