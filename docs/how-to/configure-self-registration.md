# How to (re)apply self-registration

Reapply the idempotent enrollment configuration:

```sh
docker compose exec -T server ak shell < scripts/configure-enrollment.py
```

This also corrects the type of accounts previously created by this flow, without replacing their IDs, passwords, or group memberships.

Users can register at the enrollment link on the SSO login page, at https://sso.decaneva.cloud/if/flow/decanid-enrollment/, or with **Create decanID** in Orbit. Signed-in users should sign out before opening the enrollment flow to create a different account.

If verification happens on another device than the one that started Orbit registration, return to Orbit and sign in normally with the new account.

See [About enrollment and verification](../explanation/enrollment-and-verification.md) for what the flow does and why.

## Configure password recovery

```sh
docker compose exec -T server ak shell < scripts/configure-password-recovery.py
```

The default authentication screen then includes **Forgot password?**. Users identify their account by username or email, receive a one-time reset link at the account email address, and choose a new password. Links expire after 30 minutes and are limited to five requests per ten minutes. Recovery uses the same 8-character password policy as enrollment and does not activate inactive accounts.
