# How to reapply branding

After editing the brand CSS or settings:

```sh
docker compose exec -T server ak shell < scripts/configure-branding.py
```

The first application backs up the old brand and login presentation settings to `/data/decanid-branding-backup.json` (mode 600). Authentication stages and provider permissions are independent of these presentation settings. Asset changes in `branding/` are served directly from the read-only Compose mount; CSS changes need the reapply command.

After editing email templates in `templates/email/`, recreate server and worker to clear Django's template cache:

```sh
docker compose up -d --no-deps server worker
```

When upgrading Authentik, review the asset and template paths listed in the [services reference](../reference/services-and-storage.md#branding-mounts). Design rationale: [About the decanID branding](../explanation/branding-design.md).

## Application icons

Portal icons are copies of each app's logo in `branding/app-icons/`:

```sh
docker compose exec -T server ak shell < scripts/configure-app-icons.py
```

## After an upgrade

Upgrading Authentik can restore the sign-in flow's default title ("Welcome to authentik!"), as 2026.11.0 did. Check the login page and reapply branding if it is back.
