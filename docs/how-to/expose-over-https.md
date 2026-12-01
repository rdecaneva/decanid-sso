# How to expose decanID over HTTPS and troubleshoot it

1. Point the `sso.decaneva.cloud` DNS A record at the current public ingress IP, and forward TCP ports 80 and 443 to the Docker host.
2. Make sure the sibling [`decan-cloud-nginx`](https://github.com/rdecaneva/decan-cloud-nginx) stack is running; its route maps `sso.decaneva.cloud` to `authentik-sso:9000`.
3. Check the route:

```sh
python3 ../decan-cloud-nginx/scripts/check-routes.py --trusted
```

## If certificate issuance fails

Correct DNS or the public port forwarding, then retry:

```sh
docker compose -f ../decan-cloud-nginx/compose.yaml restart certificates
```

## Reach the local listeners from another computer

```sh
ssh -L 9001:127.0.0.1:9001 <user>@<docker-host>
```

Background and current values: [Services and storage](../reference/services-and-storage.md#dns-and-https-state), [About the decanID access model](../explanation/access-model.md).
