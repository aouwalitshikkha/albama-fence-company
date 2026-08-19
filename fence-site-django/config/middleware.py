"""Extra HTTP headers for Lighthouse / PageSpeed."""


class StaticCacheMiddleware:
    """Long cache on hashed-enough static and media assets."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        path = request.path
        if path.startswith("/static/") or path.startswith("/media/"):
            response.headers["Cache-Control"] = "public, max-age=31536000, immutable"
        if path.endswith(".woff2"):
            response.headers["Content-Type"] = "font/woff2"
        return response
