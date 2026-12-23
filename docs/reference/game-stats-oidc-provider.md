# Game Stats OIDC provider

| Setting | Value |
| --- | --- |
| Application slug / client ID | `game-stats` |
| Issuer | `https://sso.decaneva.cloud/application/o/game-stats/` |
| Callback | `https://stats.decaneva.cloud/auth/callback` |
| Post-logout redirect | `https://stats.decaneva.cloud/` |
| Scopes | `openid profile email` |
| Access groups | `stats-admins` (administration), `stats-users` (general access) |

Public client, authorization code with PKCE S256, RSA-signed tokens, strict redirect matching, five-minute access tokens. The `decanID groups` mapping puts group names in the `groups` claim; Game Stats derives admin rights from `stats-admins` at each sign-in and links players on a verified email.

Applied by `scripts/configure-game-stats.py` (run inside Authentik with `ak shell`), which also adds the operator account to both groups and marks its email verified. App side: `../game-stats/docs/how-to/sign-in-with-decanid.md`.
