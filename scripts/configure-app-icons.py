"""Set each application's portal icon to that app's own logo (files in branding/app-icons/).
Run: docker compose exec -T server ak shell < scripts/configure-app-icons.py
"""
from authentik.core.models import Application

base = "https://sso.decaneva.cloud/static/dist/custom/app-icons/"
for slug, icon in [("imperium", "orbit.svg"), ("mtg-tabletop", "mtg-tabletop.svg"), ("mtg-dev", "mtg-tabletop.svg")]:
    app = Application.objects.get(slug=slug)
    app.meta_icon = base + icon
    app.full_clean(validate_unique=False, exclude=["provider"])
    app.save()
    print("RESULT", slug, app.meta_icon)
