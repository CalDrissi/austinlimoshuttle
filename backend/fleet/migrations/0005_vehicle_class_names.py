"""Rename the seeded vehicles from model names to class names (owner decision).

The slug is the stable key and does not change. Each row is renamed only when
it still carries the old seed name, so a vehicle an operator already renamed
(including the production rename handled separately) is left untouched and the
migration is a no-op there.
"""

from django.db import migrations

# slug -> (old seed name, confirmed class name)
RENAMES = {
    "cadillac-escalade": ("Cadillac Escalade", "First Class SUV"),
    "chevrolet-suburban": ("Chevrolet Suburban", "Business SUV"),
    "mercedes-e-class": ("Mercedes-Benz E-Class", "Business Class Sedan"),
    "mercedes-sprinter": ("Mercedes-Benz Sprinter", "Sprinter Van"),
    "chrysler-300-limo": ("Chrysler 300 Stretch Limo", "Stretch Limousine"),
}


def rename_to_class_names(apps, schema_editor):
    Vehicle = apps.get_model("fleet", "Vehicle")
    for slug, (old_name, new_name) in RENAMES.items():
        Vehicle.objects.filter(slug=slug, name=old_name).update(name=new_name)


def rename_back(apps, schema_editor):
    Vehicle = apps.get_model("fleet", "Vehicle")
    for slug, (old_name, new_name) in RENAMES.items():
        Vehicle.objects.filter(slug=slug, name=new_name).update(name=old_name)


class Migration(migrations.Migration):

    dependencies = [
        ("fleet", "0004_seed_default_rate_cards"),
    ]

    operations = [
        migrations.RunPython(rename_to_class_names, rename_back),
    ]
