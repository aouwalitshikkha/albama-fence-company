from django.views.generic import DetailView, ListView

from static_page.views import EstimateFormMixin

from .models import Category, Post


def published_posts_qs():
    """Published posts only, newest first."""
    return Post.objects.filter(status=Post.Status.PUBLISHED).select_related("category")


class BlogHomeView(EstimateFormMixin, ListView):
    """
    Blog listing — /blog/

    - Category filter via ?category=<slug>
    - Page 1: first post as featured, rest in grid
    - Paginated (9 per page)
    """

    model = Post
    template_name = "blog.html"
    context_object_name = "posts"
    paginate_by = 9
    estimate_form_prefix = "blog"

    def get_queryset(self):
        qs = published_posts_qs()
        category_slug = self.request.GET.get("category")
        if category_slug:
            qs = qs.filter(category__slug=category_slug)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        posts = list(context["posts"])
        page_obj = context.get("page_obj")
        is_first_page = page_obj is None or page_obj.number == 1
        active = self.request.GET.get("category", "")

        context["categories"] = Category.objects.all()
        context["active_category"] = active
        context["page_title"] = "Fence Tips & Blog"

        # Featured = newest on page 1 only (when no empty list)
        if is_first_page and posts:
            context["featured_post"] = posts[0]
            context["grid_posts"] = posts[1:]
        else:
            context["featured_post"] = None
            context["grid_posts"] = posts

        return context


class BlogDetailView(DetailView):
    """Single post — /blog/<slug>/"""

    model = Post
    template_name = "blog-detail.html"
    context_object_name = "post"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        qs = Post.objects.select_related("category")
        if self.request.user.is_staff:
            return qs
        return published_posts_qs()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = self.object
        context["learn_points"] = post.get_learn_points_list()
        context["related_posts"] = (
            published_posts_qs()
            .exclude(pk=post.pk)
            .filter(category=post.category)[:3]
            if post.category_id
            else published_posts_qs().exclude(pk=post.pk)[:3]
        )
        return context
