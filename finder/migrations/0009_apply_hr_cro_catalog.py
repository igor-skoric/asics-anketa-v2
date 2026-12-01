"""Primeni CRO links.json na HR nakon što Variant.available postoji."""

from django.db import migrations


def apply_hr_cro_catalog(apps, schema_editor):
    Market = apps.get_model("finder", "Market")
    Shoe = apps.get_model("finder", "Shoe")
    RecommendationItem = apps.get_model("finder", "RecommendationItem")
    if not Market.objects.filter(pk="hr").exists():
        return
    # Već usklađeno (prod ili raniji uvoz): ne diraj ručne izmene.
    if Shoe.objects.filter(market_id="hr", key="gel-nimbus-tr").exists():
        return
    if RecommendationItem.objects.filter(
        recommendation__market_id="hr",
        recommendation__path_id="trail/protection/smooth",
        shoe__key="gel-nimbus-tr",
    ).exists():
        return
    from finder.store_sync import sync_market_from_links

    sync_market_from_links(
        "hr",
        scrape=False,
        download_missing_images=False,
        replace_catalog=True,
    )


class Migration(migrations.Migration):
    dependencies = [
        ("finder", "0008_variant_available"),
    ]

    operations = [
        migrations.RunPython(apply_hr_cro_catalog, migrations.RunPython.noop),
    ]
