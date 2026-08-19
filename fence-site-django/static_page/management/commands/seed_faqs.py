from django.core.management.base import BaseCommand

from static_page.models import FAQ

# Matches former hardcoded FAQ page content (cleaned of demo "Placeholder" tags).
SEED_FAQS = [
    {
        "question": "What types of fences do you install?",
        "answer": (
            "We install wood, vinyl, aluminum, ornamental, and chain-link fences for "
            "residential and commercial properties. Our team helps you choose the best "
            "material for privacy, security, budget, and style."
        ),
        "sort_order": 10,
        "open_by_default": True,
    },
    {
        "question": "Do you offer free estimates?",
        "answer": (
            "Yes. Free estimates are available for most projects. Call (205) 555-0199 "
            "or use the form on this page."
        ),
        "sort_order": 20,
    },
    {
        "question": "How long does fence installation usually take?",
        "answer": (
            "Most residential installs take about one to three days, depending on length, "
            "material, terrain, and weather. Larger or custom jobs may take longer. We’ll "
            "give you a clear timeline with your quote."
        ),
        "sort_order": 30,
    },
    {
        "question": "Can you repair my existing fence?",
        "answer": (
            "Yes. We repair leaning posts, damaged panels, broken gates, and storm damage. "
            "Sometimes a repair is enough; if replacement is smarter, we’ll say so honestly."
        ),
        "sort_order": 40,
    },
    {
        "question": "Do you install gates?",
        "answer": (
            "Yes. Walk gates, driveway gates, and custom entries matched to your fence "
            "material. Manual and automated options can be discussed on your estimate."
        ),
        "sort_order": 50,
    },
    {
        "question": "Do I need a permit for a new fence?",
        "answer": (
            "Permit rules vary by city and HOA in Alabama. We can help you understand "
            "typical requirements during the estimate process. Always check local codes "
            "before install."
        ),
        "sort_order": 60,
    },
    {
        "question": "Do you offer financing or military discounts?",
        "answer": (
            "Financing options and military discounts may be available. Mention any "
            "discount when you request your estimate. Terms and eligibility will be "
            "confirmed with your quote."
        ),
        "sort_order": 70,
    },
    {
        "question": "What warranty do you provide?",
        "answer": (
            "We provide a 1-year workmanship warranty. Material warranties depend on the "
            "manufacturer. Final warranty details will be confirmed on your proposal."
        ),
        "sort_order": 80,
    },
    {
        "question": "How soon can you start my project?",
        "answer": (
            "Timing depends on material availability and current schedule. Once your "
            "estimate is approved, we’ll confirm an install date and keep you updated."
        ),
        "sort_order": 90,
    },
    {
        "question": "Which areas do you serve?",
        "answer": (
            "We serve Huntsville, Madison, Decatur, Athens, and surrounding North Alabama "
            "communities. Don’t see your city? Call — we may still cover you."
        ),
        "sort_order": 100,
    },
]


class Command(BaseCommand):
    help = "Seed FAQ items for the FAQ page (skips questions that already exist)."

    def handle(self, *args, **options):
        created_count = 0
        for item in SEED_FAQS:
            _, created = FAQ.objects.get_or_create(
                question=item["question"],
                defaults={
                    "answer": item["answer"],
                    "sort_order": item["sort_order"],
                    "is_published": True,
                    "open_by_default": item.get("open_by_default", False),
                },
            )
            if created:
                created_count += 1
                self.stdout.write(f"  + {item['question']}")

        total = FAQ.objects.count()
        self.stdout.write(
            self.style.SUCCESS(
                f"Seed complete: {created_count} created, {total} FAQ(s) total."
            )
        )
