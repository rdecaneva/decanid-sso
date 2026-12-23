"""Configure the Game Stats OIDC application and its access groups.

Run: docker compose exec -T server ak shell < scripts/configure-game-stats.py
Groups: stats-admins (app administration) and stats-users (general access). Neither grants
Authentik superuser rights. Existing memberships are preserved; the operator account
(DECANID_STATS_OPERATOR, default decan0505) joins both groups and gets a verified email so
Game Stats can link its existing player record on first sign-in.
"""
import os
from django.db import transaction
from authentik.core.models import Application, Group, User
from authentik.crypto.models import CertificateKeyPair
from authentik.flows.models import Flow
from authentik.policies.models import PolicyBinding
from authentik.providers.oauth2.models import OAuth2Provider, ScopeMapping
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPrivateKey

slug = "game-stats"
origin = "https://stats.decaneva.cloud"
operator = os.environ.get("DECANID_STATS_OPERATOR", "decan0505")

with transaction.atomic():
    signing_key = next(key for key in CertificateKeyPair.objects.exclude(key_data="")
                       if isinstance(key.private_key, RSAPrivateKey))
    provider, _ = OAuth2Provider.objects.update_or_create(client_id=slug, defaults={
        "name": "Game Stats", "client_type": "public", "client_secret": "",
        "authorization_flow": Flow.objects.get(slug="default-provider-authorization-implicit-consent"),
        "invalidation_flow": Flow.objects.get(slug="default-invalidation-flow"),
        "grant_types": ["authorization_code"],
        "_redirect_uris": [
            {"matching_mode": "strict", "url": origin + "/auth/callback", "redirect_uri_type": "authorization"},
            {"matching_mode": "strict", "url": origin + "/", "redirect_uri_type": "logout"},
        ],
        "issuer_mode": "per_provider", "signing_key": signing_key,
        "access_token_validity": "minutes=5", "include_claims_in_id_token": True,
    })
    mappings = [ScopeMapping.objects.get(managed=f"goauthentik.io/providers/oauth2/scope-{name}")
                for name in ["openid", "profile"]]
    groups_mapping, _ = ScopeMapping.objects.update_or_create(name="decanID groups", defaults={
        "scope_name": "profile",
        "expression": 'return {"groups": sorted(group.name for group in request.user.all_groups())}',
    })
    # The built-in email scope always reports email_verified false; use the account's real flag.
    verified_email, _ = ScopeMapping.objects.update_or_create(name="decanID verified email", defaults={
        "scope_name": "email",
        "expression": 'return {"email": request.user.email, "email_verified": request.user.attributes.get("email_verified", False) is True}',
    })
    provider.property_mappings.set([*mappings, groups_mapping, verified_email])
    app, _ = Application.objects.update_or_create(slug=slug, defaults={
        "name": "Game Stats", "provider": provider, "meta_launch_url": origin,
        "policy_engine_mode": "any",
    })
    admins, _ = Group.objects.get_or_create(name="stats-admins", defaults={"is_superuser": False})
    users, _ = Group.objects.get_or_create(name="stats-users", defaults={"is_superuser": False})
    if admins.is_superuser or users.is_superuser:
        raise ValueError("Game Stats access groups must not grant Authentik superuser rights")
    if PolicyBinding.objects.filter(target=app).exclude(group__name__in=[admins.name, users.name]).exists():
        raise ValueError("Game Stats application has unrelated access bindings; reconcile before applying")
    for order, group in enumerate([admins, users], start=100):
        PolicyBinding.objects.update_or_create(target=app, group=group, defaults={
            "order": order, "enabled": True, "negate": False, "policy": None, "user": None,
        })
    person = User.objects.get(username=operator)
    person.groups.add(admins, users)
    if not person.attributes.get("email_verified"):
        person.attributes["email_verified"] = True
        person.save(update_fields=["attributes"])

print("Configured Game Stats OIDC provider (strict callbacks, stats-admins/stats-users bindings).")
