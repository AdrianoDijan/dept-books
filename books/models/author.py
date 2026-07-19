from typing import TYPE_CHECKING

from django.contrib.auth.models import User
from django.db import models, transaction
from wagtail.admin.panels import FieldPanel
from wagtail.images.models import Image
from wagtail.snippets.models import register_snippet
from wagtail.search import index
from ..models.mixins import TimestampingMixin
from ..utils import random_string

if TYPE_CHECKING:
    from ..models.book import Book


@register_snippet
class Author(models.Model):
    name = models.CharField(max_length=255)
    bio = models.TextField()
    image = models.ForeignKey(Image, null=True, on_delete=models.CASCADE)
    date_of_birth = models.DateField()
    user = models.ForeignKey(User, null=False, on_delete=models.CASCADE)
    books: models.QuerySet[Book]

    panels = [
        FieldPanel("name"),
        FieldPanel("bio"),
        FieldPanel("image"),
        FieldPanel("date_of_birth"),
        FieldPanel("user"),
    ]

    def __str__(self) -> str:
        return self.name


@register_snippet
class AuthorRequest(TimestampingMixin, models.Model):
    name = models.CharField(max_length=255)
    bio = models.TextField()
    image = models.ForeignKey(Image, null=True, on_delete=models.CASCADE)
    date_of_birth = models.DateField()
    email = models.EmailField()
    approved = models.BooleanField(default=False)

    def __str__(self) -> str:
        return self.name

    panels = [
        FieldPanel("approved"),
        FieldPanel("name", read_only=True),
        FieldPanel("bio", read_only=True),
        FieldPanel("image", read_only=True),
        FieldPanel("date_of_birth", read_only=True),
        FieldPanel("email", read_only=True),
    ]

    def save(self, *args, **kwargs) -> None:
        """Store the author request.

        On approval, create a new user and author with the same name, bio, image, date_of_birth, and email.
        The initial password is a random string, the reset link to be emailed to the user.
        """
        with transaction.atomic():
            if self.approved and not User.objects.filter(email=self.email).exists():
                first, last = self.name.split(" ", 1) if " " in self.name else (self.name, "")
                user = User.objects.create_user(
                    first_name=first,
                    last_name=last,
                    username=self.email,
                    email=self.email,
                    password=random_string(10),
                    is_staff=False,
                    is_superuser=False,
                    is_active=True,
                )
                Author.objects.create(
                    name=self.name, bio=self.bio, image=self.image, date_of_birth=self.date_of_birth, user=user
                )

        super().save(*args, **kwargs)
