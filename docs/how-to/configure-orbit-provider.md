# How to (re)apply the Orbit OIDC provider configuration

```sh
docker compose exec -T server ak shell < scripts/configure-imperium.py
```

Reprovisioning keeps both the Orbit and legacy `imperium.decaneva.cloud` callback origins. Values applied: [Orbit OIDC provider reference](../reference/orbit-oidc-provider.md).

Application source and its configuration are in the sibling `imperium` repository (the Orbit app). Its Compose project name remains `ti4-turn-tracker` to retain the existing volume. Its endpoint `/api/auth/register` starts registration; `/api/auth/login` starts ordinary sign-in.

Do not use `default-provider-invalidation-flow` for this provider: it has no logout stage. Orbit's provider uses `default-invalidation-flow`.
