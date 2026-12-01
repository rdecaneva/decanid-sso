# Orbit OIDC provider

| Setting | Value |
| --- | --- |
| Application slug / client ID (compatibility) | `imperium` |
| Issuer, including trailing slash | `https://sso.decaneva.cloud/application/o/imperium/` |
| Discovery | `https://sso.decaneva.cloud/application/o/imperium/.well-known/openid-configuration` |
| Callback | `https://orbit.decaneva.cloud/auth/callback` |
| Post-logout redirect | `https://orbit.decaneva.cloud/` |
| Scopes | `openid profile email offline_access` |
| App administrator group | `orbit-admins` |
| Logout flow | `default-invalidation-flow` |

Strict callback/logout URLs also exist for the legacy `imperium.decaneva.cloud` hostname.

The public OAuth2 provider uses authorization code with PKCE S256, RSA-signed tokens, strict callback/logout URL matching, five-minute access tokens, and refresh tokens valid for up to ten hours. Orbit discovers authorization, token, JWKS, and logout endpoints and validates signatures, issuer, audience, subject, expiry, and initial nonce.

Tokens are stored on Orbit's server; its browser cookie is opaque, HttpOnly, SameSite=Lax, and Secure over HTTPS. Signed group claims grant application administration. The email scope reports `email_verified` only when the account has the explicit verified-email attribute set by enrollment.

Orbit hosting and administration require explicit `orbit-admins` membership; there is no subject-ID or shared-admin override. Granting this group does not grant Authentik administration.

Orbit saves verified user subjects in server sessions and derives game ownership from the `(issuer, subject)` pair. Accounts have separate libraries across identities; no email/username-based ownership migration occurs. Existing browser-owned games can be linked from the original browser with **Link this browser's games**. Existing game data remains in Orbit's original `ti4-turn-tracker_game_data` volume.

## MTG dev client

Public client `mtg-dev`; issuer `https://sso.decaneva.cloud/application/o/mtg-dev/`; callback `https://mtg-dev.decaneva.cloud/auth/callback`; post-logout redirect `https://mtg-dev.decaneva.cloud/`.

Its approved existing users were provisioned from MTG's isolated dev roster with unusable initial passwords; they set decanID passwords through the recovery flow. The subject map is linked to existing MTG user IDs, so decks, games and settings remain attached to the same MTG accounts.

Procedure to apply it: `../mtg-tabletop/docs/how-to/enable-decanid-sign-in-on-dev.md`.
