# How to verify the deployment

```sh
python3 ../decan-cloud-nginx/scripts/check-routes.py --trusted
cd ../imperium
npm test
npm run build
BASE_URL=http://127.0.0.1:5173 node tests/auth-browser.mjs
```

## Registration check

Use a separate test account and remove only that account afterward; do not repurpose an operator account. Registration should:

- reject short passwords,
- keep accounts inactive until the email link is followed,
- record `email_verified`,
- return Orbit signups through its OIDC callback, and
- leave new users without administrator privileges.

## Session and portal check

`../imperium/tests/sso-session-browser.mjs` checks portal access, denied administrator APIs, full SSO logout, and registration after logout. Supply a dedicated regular test account through `SSO_TEST_USERNAME` and `SSO_TEST_PASSWORD` in the environment, then run the script from the Orbit directory. It does not create users or games.

## Last recorded results

The Orbit migration passed its application test suite and production build. Browser checks covered sign-in/admin controls at 1440, 768, and 390 pixels; live tests exercised OIDC login, application administrator claims, token refresh, local logout, and the Authentik end-session endpoint. Public ingress routes passed trusted HTTPS checks. The live enrollment check passed email verification, ordinary-user authorization, and the Orbit callback; its temporary test account was removed afterward. The updated branded Gmail test was confirmed delivered, and the session/portal script passed all checks.
