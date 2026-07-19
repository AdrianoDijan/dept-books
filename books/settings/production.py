# ruff: noqa: F403,F405
from .base import *  # pylint: disable=wildcard-import,unused-wildcard-import

DEBUG = False

# ManifestStaticFilesStorage is recommended in production, to prevent
# outdated JavaScript / CSS assets being served from cache
# (e.g. after a Wagtail upgrade).
# See https://docs.djangoproject.com/en/6.0/ref/contrib/staticfiles/#manifeststaticfilesstorage
STORAGES["staticfiles"]["BACKEND"] = "django.contrib.staticfiles.storage.ManifestStaticFilesStorage"

try:
    from .local import *  # pylint: disable=import-outside-toplevel,wildcard-import,unused-wildcard-import
except ImportError:
    pass
