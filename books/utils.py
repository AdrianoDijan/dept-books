import random
import re
import string
from io import BytesIO
from typing import Any

from datauri import DataURI
from django.core.exceptions import ValidationError
from django.core.files.images import ImageFile
from django.utils.translation import gettext_lazy as _

from .exceptions import InvalidImageTypeAPIError

ISBN_PATTERN = re.compile("^(?=(?:[^0-9]*[0-9]){10}(?:(?:[^0-9]*[0-9]){3})?$)[\\d-]+$")


def validate_isbn(value: Any) -> None:
    if not ISBN_PATTERN.match(value):
        raise ValidationError(_("%(value)s is not a valid ISBN"), params={"value": value})


def random_string(length: int) -> str:
    return "".join(random.choices(string.ascii_letters + string.digits, k=length))


def get_image_file(datauri: DataURI) -> ImageFile:
    """Get an image file from a data URI.

    Args:
        datauri: The data URI

    Returns:
        An image file
    """
    image_file = BytesIO(datauri.data)
    filetype = datauri.mimetype

    mapping = {
        "image/jpeg": "jpg",
        "image/png": "png",
    }

    if not (extension := mapping.get(filetype)):
        raise InvalidImageTypeAPIError(f"Unsupported image type: {filetype}")

    return ImageFile(name=f"image.{extension}", file=image_file)
