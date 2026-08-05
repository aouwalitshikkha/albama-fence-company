import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django

django.setup()
from django.test import Client

c = Client(HTTP_HOST="localhost")
r = c.get("/")
h = r.content.decode()
print("status", r.status_code)
print("csrf", "csrfmiddlewaretoken" in h)
print("hero_name", "id_hero_name" in h)
print("name_attr", 'name="name"' in h)
print("Wood fencing", "Wood fencing" in h)
print("estimate_form context", r.context and "estimate_form" in r.context)
