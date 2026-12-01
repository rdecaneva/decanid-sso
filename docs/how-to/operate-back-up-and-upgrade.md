# How to operate, back up, and upgrade decanID

## Day-to-day

```sh
docker compose ps
docker compose logs --tail=100 server worker
docker compose stop
docker compose up -d
docker compose down
```

`docker compose down` preserves volumes; **`docker compose down -v` permanently deletes the installation data**.

## Back up

Back up PostgreSQL, the data volume, `.env`, and any private bootstrap/SMTP files securely. Database backups include account credentials and session tokens. Preserve the secret key and database password when restoring. Back up the shared ingress's Let's Encrypt volumes separately. Do not commit secrets or dump expanded `docker compose config` output into logs.

## Upgrade

1. Back up first.
2. Review Authentik's release notes and official Compose changes.
3. Update the pinned tag, pull, and recreate.
4. Repeat the [verification checks](verify-the-deployment.md): health, proxy, sign-in, registration/email-verification, and logout.

The setup is based on the [official Docker Compose installation](https://docs.goauthentik.io/install-config/install/docker-compose), adapted for the shared proxy, named storage, and versioned branding.
