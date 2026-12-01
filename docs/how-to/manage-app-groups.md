# How to manage app access groups

Manage membership in **Directory → Groups** in Authentik. Group names and meanings are in the [groups reference](../reference/groups.md).

## Validate, apply, and verify the Orbit groups

```sh
# Validate without saving database changes:
docker compose exec -T -e DECANID_GROUPS_DRY_RUN=1 server ak shell < scripts/configure-app-groups.py
# Apply to Orbit:
docker compose exec -T server ak shell < scripts/configure-app-groups.py
# Verify access, group claims, and enrollment using rolled-back test users:
docker compose exec -T server ak shell < scripts/check-app-groups.py
```

The script backs up affected groups, memberships, bindings, mapping names, and the enrollment policy to a private `/data/decanid-imperium-groups-before-*.json` file. It binds the app access groups with **ANY** matching and installs the shared `decanID groups` profile mapping, including inherited memberships. It refuses applications with unrelated bindings so it cannot silently override another access policy.

## Add groups for another OIDC app

Run the apply command with `-e DECANID_APP_SLUG=<app-slug>`. This creates `<app-slug>-admin` and `<app-slug>-user`, binds those alongside `decanid-admins`, and attaches the shared mapping. Configure that app to recognize `decanid-admins` or `<app-slug>-admin` as its administrator role; assign general users explicitly. Only Orbit receives the initial membership migration and automatic verified-signup access.

Membership changes take effect in newly issued tokens. Orbit access tokens last five minutes; sign in again to apply changes immediately.

## Link MTG dev to decanID

See the MTG repository guide `docs/how-to/enable-decanid-sign-in-on-dev.md` (sibling checkout `../mtg-tabletop`).
