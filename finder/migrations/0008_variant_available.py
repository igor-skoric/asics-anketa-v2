from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("finder", "0007_hr_cro_store_urls"),
    ]

    operations = [
        migrations.AddField(
            model_name="variant",
            name="available",
            field=models.BooleanField(
                default=True,
                help_text="Isključi da sakriješ boju/link bez brisanja. Uključi ponovo kad se vrati na stanje.",
                verbose_name="Prikazana u anketi",
            ),
        ),
    ]
