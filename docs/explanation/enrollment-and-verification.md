# About enrollment and verification

The `decanid-enrollment` flow collects a unique username, name, email, password, and password confirmation. Passwords require at least 8 characters. The user-write stage creates an **inactive regular internal user** in `users/decanid`, belonging initially to `decanid-users`; successful email verification adds `orbit-users` for general Orbit access.

The mandatory email stage sends a verification link valid for 30 minutes. Opening that link and pressing **Continue** activates the account, records `email_verified`, and completes sign-in. The confirmation step exists so mail-link previews cannot complete enrollment automatically. Enrollment email resends are limited to five attempts per ten minutes.

## Why internal users

Internal is Authentik's portal-enabled user type: it provides the application dashboard and personal settings, not administrator privileges. New accounts do not receive Authentik administration or the `orbit-admins` group. Accounts created by the earlier external-user configuration were repaired in place by reapplying the enrollment script, without replacing their IDs, passwords, or group memberships; existing accounts and passwords are preserved.

## Registration from Orbit

Registration preserves the OIDC authorization request, PKCE verifier, state, nonce, and intended return path. The browser-bound pending login lasts one hour to allow time for email verification; ordinary sign-in keeps its five-minute limit. Verification returns through Orbit's normal callback, so the link should be completed in the same browser that started registration.

## Logout and re-registration

Orbit's logout clears both the local application session and the Authentik SSO session, which permits a subsequent **Create decanID** action; enrollment intentionally still requires an unauthenticated session.

To (re)apply the flow, see [How to (re)apply self-registration](../how-to/configure-self-registration.md).
