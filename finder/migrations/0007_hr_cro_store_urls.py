"""Uvezi CRO Sport Vision .hr linkove u živi HR katalog.

Napomena: živi sync je prebačen u 0009, jer 0008 dodaje Variant.available,
a ORM iz store_sync očekuje tu kolonu. Okruženja koja su već primenila stari
0007 sync zadržavaju katalog; nova okruženja dobijaju CRO uvoz u 0009.
"""

from django.db import migrations


def apply_hr_cro_catalog(apps, schema_editor):
    # Zadržano kao no-op radi već deployovanih baza. Vidi 0009.
    return


class Migration(migrations.Migration):
    dependencies = [
        ("finder", "0006_editor_profile"),
    ]

    operations = [
        migrations.RunPython(apply_hr_cro_catalog, migrations.RunPython.noop),
    ]
