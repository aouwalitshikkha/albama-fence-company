from django.apps import AppConfig


class BlogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'blog'

    def ready(self):
        from config.signals import connect_content_models

        from .models import Category, Post

        connect_content_models(Post, Category)
