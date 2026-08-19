"""
Full-page GET cache for anonymous visitors.

Cache key is path + query only (not cookies), so one stored response
can be reused. CSRF form fields are synced from the csrftoken cookie
in static/js/main.js so posted forms still validate.
"""

from functools import wraps
from hashlib import md5

from django.core.cache import cache
from django.http import HttpResponse
from django.template.response import SimpleTemplateResponse
from django.utils.cache import patch_cache_control, patch_response_headers

CACHE_PREFIX = "http-resp:v1:"


def _cache_key(request):
    path = request.get_full_path()
    return CACHE_PREFIX + md5(path.encode("utf-8")).hexdigest()


def _clone_response(stored):
    response = HttpResponse(
        content=stored["content"],
        status=stored["status"],
        content_type=stored.get("content_type"),
    )
    for header, value in stored.get("headers") or []:
        if header.lower() == "set-cookie":
            continue
        response[header] = value
    return response


def _should_bypass(request):
    if request.method != "GET":
        return True
    user = getattr(request, "user", None)
    if user is not None and user.is_authenticated:
        return True
    if request.GET.get("estimate"):
        return True
    return False


def cache_anonymous_get(timeout=60):
    """Cache successful GET HTML for anonymous users for `timeout` seconds."""

    def decorator(view_func):
        @wraps(view_func)
        def wrapped(request, *args, **kwargs):
            if _should_bypass(request):
                return view_func(request, *args, **kwargs)

            key = _cache_key(request)
            stored = cache.get(key)
            if stored is not None:
                return _clone_response(stored)

            response = view_func(request, *args, **kwargs)

            def store(rendered):
                if rendered.status_code != 200 or getattr(rendered, "streaming", False):
                    return
                patch_response_headers(rendered, timeout)
                patch_cache_control(rendered, public=True, max_age=timeout)
                cache.set(
                    key,
                    {
                        "content": rendered.content,
                        "status": rendered.status_code,
                        "content_type": rendered.get("Content-Type"),
                        "headers": [
                            (name, value)
                            for name, value in rendered.items()
                            if name.lower() != "set-cookie"
                        ],
                    },
                    timeout,
                )

            if isinstance(response, SimpleTemplateResponse):
                response.add_post_render_callback(store)
            else:
                store(response)
            return response

        return wrapped

    return decorator
