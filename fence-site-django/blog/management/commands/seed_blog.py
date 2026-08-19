from django.core.management.base import BaseCommand

from blog.models import Category, Post

SAMPLE_POSTS = [
    {
        "slug": "how-to-prepare-for-fence-installation",
        "title": "How to Prepare for Fence Installation",
        "category_slug": "tips-guides",
        "category_name": "Tips & guides",
        "learn_points": (
            "How to confirm property lines before install day\n"
            "Why utility locates matter and how to request them\n"
            "How to clear the fence line for a faster, cleaner job\n"
            "What to decide about materials and gate placement first"
        ),
        "meta_description": (
            "Steps to prepare for fence installation in Alabama: "
            "property lines, utilities, yard prep, and what to expect."
        ),
        "body": """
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
<p>When you’re ready, <a href="/contact/">request a free estimate</a> and we’ll walk the plan with you.</p>
""".strip(),
    },
    {
        "slug": "benefits-of-professional-fence-builders",
        "title": "3 Key Benefits of Working With Professional Fence Builders",
        "category_slug": "tips-guides",
        "category_name": "Tips & guides",
        "learn_points": (
            "How pros save time versus DIY installs\n"
            "Why permits and HOA rules matter\n"
            "How quality install improves fence longevity"
        ),
        "meta_description": (
            "Why hiring professional fence builders saves time, avoids permit issues, "
            "and improves longevity for Alabama homes."
        ),
        "body": """
<p class="lead">A fence is a long-term investment. Hiring experienced builders pays off in clean lines, solid posts, and fewer callbacks.</p>
<h2>1. Speed and efficiency</h2>
<p>Pros show up with the right tools, crew, and material plan. Most residential installs finish in one to three days.</p>
<h2>2. Permits and property lines</h2>
<p>Local rules and HOAs vary across North Alabama. Professionals help you avoid costly placement mistakes.</p>
<h2>3. Longevity</h2>
<p>Correct post depth, drainage, and fasteners keep wood, vinyl, and metal fences standing through Alabama weather.</p>
""".strip(),
    },
    {
        "slug": "choosing-the-right-fencing-material",
        "title": "Choosing the Right Fencing Material for Your Needs",
        "category_slug": "materials",
        "category_name": "Materials",
        "learn_points": (
            "When wood privacy fencing is the best fit\n"
            "Pros of vinyl for low maintenance\n"
            "When chain link or aluminum makes sense"
        ),
        "meta_description": (
            "Wood vs vinyl vs chain link vs aluminum — a quick fencing material guide "
            "for Alabama homeowners."
        ),
        "body": """
<p class="lead">Wood, vinyl, chain link, and aluminum each solve different privacy, budget, and style goals.</p>
<h2>Wood</h2>
<p>Classic privacy and curb appeal. Needs periodic staining or sealing in our climate.</p>
<h2>Vinyl</h2>
<p>Low maintenance and a clean modern look — popular with HOAs.</p>
<h2>Chain link</h2>
<p>Durable and cost-effective for security and large perimeters.</p>
<h2>Aluminum &amp; ornamental</h2>
<p>Elegant, rust-resistant options with lasting curb appeal.</p>
<p>Not sure which fits your yard? <a href="/contact/">Ask for a free estimate</a>.</p>
""".strip(),
    },
    {
        "slug": "popular-fence-design-ideas",
        "title": "Popular Fence Design Ideas for a Modern Home",
        "category_slug": "design",
        "category_name": "Design ideas",
        "learn_points": (
            "Horizontal and board-on-board privacy styles\n"
            "Mixing materials for modern curb appeal\n"
            "Gate placement that fits daily use"
        ),
        "meta_description": (
            "Modern fence design ideas that boost curb appeal while keeping privacy and security."
        ),
        "body": """
<p class="lead">Today’s fence designs balance privacy, security, and style — without looking like a stockade.</p>
<h2>Horizontal privacy boards</h2>
<p>A contemporary look that pairs well with modern exteriors.</p>
<h2>Board-on-board wood</h2>
<p>Full privacy with a thicker, premium appearance.</p>
<h2>Mixed materials</h2>
<p>Wood with metal posts, or aluminum with privacy screens, can match architecture and budget.</p>
""".strip(),
    },
    {
        "slug": "chain-link-fencing-basics",
        "title": "Things to Know About Installing Chain Link Fencing",
        "category_slug": "materials",
        "category_name": "Materials",
        "learn_points": (
            "Where chain link shines on cost and durability\n"
            "Height and gauge basics\n"
            "Privacy slats and gate options"
        ),
        "meta_description": (
            "Cost, durability, and when chain link fencing is the smart choice for Alabama properties."
        ),
        "body": """
<p class="lead">Chain link remains one of the most practical perimeter options for homes, lots, and commercial sites.</p>
<h2>Cost and durability</h2>
<p>Lower material cost and long service life make chain link ideal for larger boundaries.</p>
<h2>Heights and gauges</h2>
<p>Common residential heights range from four to six feet. Heavier gauges last longer under stress.</p>
<h2>Upgrades</h2>
<p>Privacy slats, colored coatings, and sturdy gates can refine the finished look.</p>
""".strip(),
    },
    {
        "slug": "how-long-does-a-new-fence-last",
        "title": "How Long Does a New Fence Last?",
        "category_slug": "tips-guides",
        "category_name": "Tips & guides",
        "learn_points": (
            "Typical lifespan by material type\n"
            "How Alabama weather affects wood and metal\n"
            "Simple maintenance that extends life"
        ),
        "meta_description": (
            "Fence lifespan by material and simple maintenance tips for Alabama weather."
        ),
        "body": """
<p class="lead">Lifespan depends on material, install quality, and care — especially in humid Southern weather.</p>
<ul>
<li><strong>Wood:</strong> often 10–20 years with sealing and good drainage</li>
<li><strong>Vinyl:</strong> often 20–30 years with minimal upkeep</li>
<li><strong>Chain link / aluminum:</strong> decades when posts and coatings hold up</li>
</ul>
<p>Quality posts and correct concrete depth matter as much as the panels themselves.</p>
""".strip(),
    },
]


class Command(BaseCommand):
    help = "Seed sample categories and published blog posts for local development."

    def handle(self, *args, **options):
        created_posts = 0
        for item in SAMPLE_POSTS:
            cat, _ = Category.objects.get_or_create(
                slug=item["category_slug"],
                defaults={
                    "name": item["category_name"],
                    "description": item["category_name"],
                },
            )
            # Keep category name in sync if slug already existed
            if cat.name != item["category_name"]:
                cat.name = item["category_name"]
                cat.save(update_fields=["name"])

            _, created = Post.objects.get_or_create(
                slug=item["slug"],
                defaults={
                    "title": item["title"],
                    "body": item["body"],
                    "category": cat,
                    "status": Post.Status.PUBLISHED,
                    "learn_points": item.get("learn_points", ""),
                    "meta_title": item["title"],
                    "meta_description": item.get("meta_description", ""),
                },
            )
            if created:
                created_posts += 1
                self.stdout.write(f"  + {item['title']}")

        total = Post.objects.filter(status=Post.Status.PUBLISHED).count()
        self.stdout.write(
            self.style.SUCCESS(
                f"Seed complete: {created_posts} new post(s), {total} published total."
            )
        )
