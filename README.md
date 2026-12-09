# decanID

Shared single sign-on at **https://sso.decaneva.cloud/**, powered by Authentik 2026.11.0 and PostgreSQL 16. Orbit uses decanID for account sign-in. Resend supplies SMTP delivery from **decanID <noreply@mail.decaneva.cloud>**.

## Quick start

Requires Docker Compose v2 and the shared [`decan-cloud-nginx`](https://github.com/rdecaneva/decan-cloud-nginx) ingress (external network `decan-cloud-services`).

```sh
cp .env.example .env && chmod 600 .env   # set PG_PASS and AUTHENTIK_SECRET_KEY (openssl rand -hex 32)
docker compose up -d
docker compose ps
```

Full steps: [How to deploy decanID](docs/how-to/deploy-decanid.md).

## Documentation

See [docs/README.md](docs/README.md) (how-to guides, reference, explanation).

- [Services, storage, and endpoints](docs/reference/services-and-storage.md)
- [Groups and permissions](docs/reference/groups.md)
- [Orbit OIDC provider](docs/reference/orbit-oidc-provider.md)
- [How to operate, back up, and upgrade decanID](docs/how-to/operate-back-up-and-upgrade.md)

Brand assets live in [branding/](branding/); email templates in [templates/email/](templates/email/).
