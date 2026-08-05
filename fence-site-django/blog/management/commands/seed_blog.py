from django.core.management.base import BaseCommand

from blog.models import Category, Post


class Command(BaseCommand):
    help = "Seed a sample category and blog post for local development."

    def handle(self, *args, **options):
        cat, _ = Category.objects.get_or_create(
            slug="tips-guides",
            defaults={
                "name": "Tips & guides",
                "description": "Installation and prep guides",
            },
        )
        body = """
<p class="lead">Properly installing a fence starts before the first post goes in the ground. A little prep saves time, money, and headaches on install day.</p>
<p>Whether you are adding privacy for a Huntsville backyard or replacing a storm-damaged fence in Madison, these steps help our crew work efficiently and protect your property.</p>
<h2>1. Confirm property lines</h2>
<p>Know where your property ends before you plan a fence. Check surveys, plats, or markers.</p>
<h2>2. Check utilities</h2>
<p>Call 811 before digging. Underground lines for gas, water, electric, and communications must be marked.</p>
<ul>
<li>Request locates several days before install</li>
<li>Keep flags and marks visible for the crew</li>
<li>Tell us about septic, irrigation, or private lines</li>
</ul>
<h2>3. Clear the fence line</h2>
<p>Remove brush, debris, and outdoor furniture along the proposed line.</p>
""".strip()

        post, created = Post.objects.get_or_create(
            slug="how-to-prepare-for-fence-installation",
            defaults={
                "title": "How to Prepare for Fence Installation",
                "body": body,
                "category": cat,
                "status": Post.Status.PUBLISHED,
                "learn_points": (
                    "How to confirm property lines before install day\n"
                    "Why utility locates matter and how to request them\n"
                    "How to clear the fence line for a faster, cleaner job\n"
                    "What to decide about materials and gate placement first"
                ),
                "meta_title": "How to Prepare for Fence Installation",
                "meta_description": (
                    "Steps to prepare for fence installation in Alabama: "
                    "property lines, utilities, yard prep, and what to expect."
                ),
            },
        )
        action = "created" if created else "already exists"
        self.stdout.write(
            self.style.SUCCESS(
                f"Sample post {action}: {post.get_absolute_url()} "
                f"({post.read_time_minutes} min read)"
            )
        )
