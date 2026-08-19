import django.db.models.deletion
from django.db import migrations, models


def create_default_categories_and_assign(apps, schema_editor):
    ServiceCategory = apps.get_model("services", "ServiceCategory")
    Service = apps.get_model("services", "Service")

    residential, _ = ServiceCategory.objects.get_or_create(
        slug="residential-services",
        defaults={
            "name": "Residential Services",
            "short_description": "Fence options for homes and yards.",
            "sort_order": 10,
            "is_published": True,
        },
    )
    commercial, _ = ServiceCategory.objects.get_or_create(
        slug="commercial-services",
        defaults={
            "name": "Commercial Services",
            "short_description": "Durable systems for businesses and large sites.",
            "sort_order": 20,
            "is_published": True,
        },
    )
    gates, _ = ServiceCategory.objects.get_or_create(
        slug="gate-services",
        defaults={
            "name": "Gate Services",
            "short_description": "Walk, driveway, and custom entry gates.",
            "sort_order": 30,
            "is_published": True,
        },
    )

    residential_slugs = {
        "wood-fencing",
        "vinyl-fencing",
        "aluminum-ornamental",
        "privacy-fencing",
    }
    commercial_slugs = {"chain-link", "commercial-security", "fence-repair"}
    gate_slugs = {"gates", "walk-gates", "driveway-gates", "custom-entry-gates"}

    for svc in Service.objects.all():
        if svc.slug in gate_slugs:
            svc.category = gates
        elif svc.slug in commercial_slugs:
            svc.category = commercial
        else:
            svc.category = residential
        svc.save(update_fields=["category_id"])


def noop_reverse(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("services", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="ServiceCategory",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("name", models.CharField(max_length=120)),
                ("slug", models.SlugField(max_length=140, unique=True)),
                (
                    "short_description",
                    models.TextField(
                        blank=True,
                        help_text="Intro text under the category heading on the services page.",
                    ),
                ),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=0)),
                ("is_published", models.BooleanField(db_index=True, default=True)),
                ("meta_title", models.CharField(blank=True, max_length=255)),
                ("meta_description", models.CharField(blank=True, max_length=320)),
            ],
            options={
                "verbose_name": "service category",
                "verbose_name_plural": "service categories",
                "ordering": ["sort_order", "name"],
            },
        ),
        migrations.AddField(
            model_name="service",
            name="category",
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.PROTECT,
                related_name="services",
                to="services.servicecategory",
                help_text="Parent category: Residential, Commercial, Gate Services, etc.",
            ),
        ),
        migrations.RunPython(create_default_categories_and_assign, noop_reverse),
        migrations.AlterField(
            model_name="service",
            name="category",
            field=models.ForeignKey(
                help_text="Parent category: Residential, Commercial, Gate Services, etc.",
                on_delete=django.db.models.deletion.PROTECT,
                related_name="services",
                to="services.servicecategory",
            ),
        ),
        migrations.AlterModelOptions(
            name="service",
            options={"ordering": ["category__sort_order", "sort_order", "name"]},
        ),
    ]
