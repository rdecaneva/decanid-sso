# Services, storage, and endpoints

Shared single sign-on at **https://sso.decaneva.cloud/**, powered by Authentik 2026.11.0 and PostgreSQL 16. Resend supplies SMTP delivery from **decanID <noreply@mail.decaneva.cloud>**.

| Service | Purpose | Storage / network |
| --- | --- | --- |
| `server` | Login, portal, administration, OIDC, static branding | Private network plus shared ingress, alias `authentik-sso` |
| `worker` | Email delivery, tasks, blueprint reconciliation | Private Compose network |
| `postgresql` | Accounts, flows, provider configuration, sessions | Private Compose network; no published database port |

The Compose project name is `decanid-sso`. Restart policy is `unless-stopped`. Docker socket access is disabled; additional outposts must be managed separately.

## Volumes

Named volumes retain PostgreSQL data (`database`), uploaded data (`data`), certificates (`certs`), and custom templates (`custom-templates`). The versioned email overrides are bind mounts layered into the template volume.

## Local listeners

- HTTP: http://127.0.0.1:9002/ (port 9002 avoids Portainer's port 9000 and Valheim's port 9001).
- HTTPS: https://127.0.0.1:9443/ uses Authentik's own certificate, independently of the public Nginx certificate.
- Both bind to loopback.

## DNS and HTTPS state

Recorded November 5, 2026:

- The public IP was `172.113.63.197`; TCP ports 80 and 443 forward to the Docker host at `192.168.1.102`. Update public DNS if the ISP changes the address.
- `decan-cloud-nginx` owns the HTTP/HTTPS listeners. It maps `sso.decaneva.cloud` to `authentik-sso:9000`, terminates TLS, redirects HTTP to HTTPS, forwards WebSocket upgrades, and overwrites forwarded host/protocol/client-IP headers. The database and worker are not attached to the shared ingress network.
- A trusted Let's Encrypt certificate was issued November 5, 2026, initially expiring February 3, 2027. Renewals are checked hourly by the certificate service; both Nginx replicas detect changes and reload gracefully. Certificate state is stored in that stack's persistent volumes.

## Branding mounts

- `branding/` (SVG marks, favicon, CSS, PNG email wordmark) is mounted read-only at `/web/dist/custom` in the server.
- The PNG wordmark is mounted over `/web/dist/assets/icons/icon_left_brand.png` in both containers and embedded as `cid:logo`.
- `templates/email` is mounted read-only under `/templates/email`. It overrides the email base, transport test, account confirmation, and password reset templates; native invitation and notification templates inherit the branded base. Matching plain-text alternatives accompany custom message bodies, and HTML uses email-compatible tables and inline styles.
- Review these asset/template paths when upgrading Authentik.

## Scripts

All run as `docker compose exec -T server ak shell < scripts/<name>` unless noted.

| Script | Purpose |
| --- | --- |
| `configure-enrollment.py` | Idempotent self-registration flow |
| `configure-password-recovery.py` | Password recovery flow |
| `configure-app-groups.py` | App access groups and group-claims mapping (`DECANID_GROUPS_DRY_RUN=1`, `DECANID_APP_SLUG=<slug>`) |
| `check-app-groups.py` | Verifies access, claims, enrollment with rolled-back users |
| `configure-imperium.py` | Orbit OIDC provider/application |
| `configure-branding.py` | Brand CSS and settings |
| `configure-mtg-dev.py`, `configure-mtg-tabletop.py` | MTG dev / production OIDC providers and access bindings |
| `provision-mtg-dev-users.py`, `provision-mtg-tabletop-users.py` | Provision MTG users from an exported roster; write the Authentik subject map |
| `grant-mtg-tabletop-admin.py` | Add an account to the MTG dev admin group and write its subject mapping |
| `check-mtg-dev-user-collisions.py`, `check-mtg-prod-user-matches.py` | Pre-checks for MTG user provisioning (name/email collisions, production matches) |
| `send-test-email.py` | Branded test email (run in `worker`; `DECANID_TEST_RECIPIENT`) |
