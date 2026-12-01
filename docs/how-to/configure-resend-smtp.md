# How to configure Resend SMTP and test email

1. Verify the sending domain in Resend and add the DNS records in [Resend DNS records](../reference/resend-dns.md).
2. Put the [SMTP settings](../reference/smtp-settings.md) in `.env` (mode 600, Git-ignored). Use a sending-only, domain-restricted Resend key.
3. Both `server` and `worker` load `.env`, so recreate both:

```sh
docker compose up -d --no-deps server worker
```

4. Test delivery:

```sh
# Native Authentik transport test:
docker compose exec -T worker ak test_email <your-address>

# Branded test, queued through the normal worker:
docker compose exec -T -e DECANID_TEST_RECIPIENT=<your-address> worker ak shell < scripts/send-test-email.py
```

The native test command can report a result-handling error despite delivery; check the worker's event log and Resend delivery status before resending. The branded test helper queues the normal email task without waiting on that path.

SMTP configuration alone does not enable every email flow. Enrollment verification and account recovery are configured separately ([self-registration](configure-self-registration.md)).
