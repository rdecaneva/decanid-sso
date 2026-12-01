# Resend SMTP settings

The sending domain `mail.decaneva.cloud` is verified in Resend's `us-east-1` region. Receiving and open/click tracking are disabled. GoDaddy is the authoritative DNS provider; the existing root-domain DMARC policy is retained. DNS values: [Resend DNS records](resend-dns.md).

| Authentik setting | Value |
| --- | --- |
| `AUTHENTIK_EMAIL__HOST` | `smtp.resend.com` |
| `AUTHENTIK_EMAIL__PORT` | `587` |
| `AUTHENTIK_EMAIL__USERNAME` | `resend` |
| `AUTHENTIK_EMAIL__PASSWORD` | Private domain-restricted sending key |
| `AUTHENTIK_EMAIL__USE_TLS` | `true` (STARTTLS) |
| `AUTHENTIK_EMAIL__USE_SSL` | `false` |
| `AUTHENTIK_EMAIL__TIMEOUT` | `30` seconds |
| `AUTHENTIK_EMAIL__FROM` | `decanID <noreply@mail.decaneva.cloud>` |

The key is named **decanID SMTP**, has sending-only permission, and is restricted to this domain. Settings are active in `.env`; `.env.resend-smtp` contains the private provisioned copy. Both have mode 600 and are ignored by Git. Resend management authorization is separate from the SMTP key and is not passed to Authentik.

To apply and test, see [How to configure Resend SMTP](../how-to/configure-resend-smtp.md).
