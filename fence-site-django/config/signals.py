"""
Cache invalidation on content changes.

Content models are registered from each app's ``apps.py`` ``ready()`` so
that saving or deleting content in the admin immediately clears the
full-page HTTP cache (``http-resp:*``) and any singleton ``*_solo`` entries.

A full ``cache.clear()`` is used because LocMemCache is per-process and the
cache is small; on a shared backend this also drops every key, which is the
desired behaviour for a content update.
"""

from django.core.cache import cache
from django.db.models.signals import post_delete, post_save


def invalidate_caches(sender, **kwargs):
    cache.clear()


def connect_content_models(*models):
    """Connect post_save/post_delete on the given models to invalidate_caches."""
    for model in models:
        post_save.connect(invalidate_caches, sender=model)
        post_delete.connect(invalidate_caches, sender=model)
