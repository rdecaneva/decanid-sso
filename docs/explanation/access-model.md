# About the decanID access model

decanID is one Authentik instance shared by several applications. Access is expressed through groups bound to each application with **ANY** matching, plus a shared `decanID groups` profile mapping that puts group membership (including inherited memberships) into signed token claims. Applications decide administrator rights from those claims.

The application slug, client ID and issuer keep their original `imperium` identifiers, because game ownership is derived from `(issuer, subject)` and changing them would separate accounts from their games. The groups, by contrast, were renamed in place to `orbit-*`; they keep their group IDs, members and bindings.

Because tokens are issued with short lifetimes (five minutes for access tokens), membership changes take effect on the next token refresh, but already-issued application sessions are not synchronously revoked. "App administration" in this system covers SSO settings, not access to another person's game library.

See the [groups reference](../reference/groups.md) and [Orbit OIDC provider](../reference/orbit-oidc-provider.md).

## Orbit hostname migration

The existing application/provider are displayed as Orbit and launch https://orbit.decaneva.cloud/. Strict callback/logout URLs exist for Orbit and the legacy imperium.decaneva.cloud hostname. The application slug/client ID and issuer retain their original identifiers to preserve game ownership; the groups were renamed in place (see [About the decanID access model](access-model.md)), preserving memberships. The sibling app checkout remains named `imperium`, with its GitHub remote now `rdecaneva/orbit`.

The player-access group `orbit-users` was renamed in place from `imperium-users`, retaining members and bindings. Earlier, `imperium-admins` was renamed in place, `imperium-admin` was removed, and `decan0505` was explicitly added to `orbit-admins`.
