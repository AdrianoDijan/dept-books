from django.db import models
from wagtail.admin.panels import FieldPanel
from wagtail.images.models import Image
from wagtail.models import Page
from wagtail.snippets.models import register_snippet

from ..utils import validate_isbn
from .author import Author


@register_snippet
class Book(models.Model):
    title = models.TextField()
    isbn = models.CharField(max_length=30, unique=True, validators=[validate_isbn])
    book_author = models.ForeignKey(Author, related_name="books", on_delete=models.PROTECT)
    image = models.ForeignKey(Image, null=True, on_delete=models.PROTECT)
    categories = models.ManyToManyField("books.Category", related_name="books")

    panels = Page.content_panels + [
        FieldPanel("isbn"),
        FieldPanel("book_author"),
        FieldPanel("image"),
        FieldPanel("categories"),
    ]
