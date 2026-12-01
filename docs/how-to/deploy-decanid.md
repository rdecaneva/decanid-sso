# How to deploy decanID

Requirements: Docker with Compose v2, at least 2 CPU cores/2 GB RAM, and the shared `decan-cloud-nginx` ingress stack. The external Docker network `decan-cloud-services` must exist before starting this project.

```sh
# Once per host, if the shared ingress has not already created it:
docker network create decan-cloud-services

# On a fresh checkout, generate separate random values for both secret placeholders:
cp .env.example .env
chmod 600 .env
openssl rand -hex 32
openssl rand -hex 32
# Put the generated values into PG_PASS and AUTHENTIK_SECRET_KEY in .env.

docker compose config --quiet
docker compose up -d
docker compose ps
```

Initial database migrations can take several minutes; startup health checks can temporarily report unhealthy until initialization completes. All three services should ultimately be healthy. Keep `AUTHENTIK_SECRET_KEY` stable across restarts and upgrades.

Initialize an administrator before exposing a fresh installation publicly. Existing operators can use their own administrator account. The original bootstrap account is `akadmin`; its initially generated password was saved in the Git-ignored `.env.initial-admin` file, which does not track later password changes.

Next: [How to expose decanID over HTTPS](expose-over-https.md). Service details: [Services and storage](../reference/services-and-storage.md).
