"""Configure the Blood on the Clocktower table OIDC application and its access groups.

Run: docker compose exec -T server ak shell < scripts/configure-botc.py
Groups: botc-admins (app administration) and botc-users (general access). Neither grants
Authentik superuser rights. Existing memberships are preserved; the operator account
(DECANID_BOTC_OPERATOR, default decan0505) joins both groups and gets a verified email so
Blood on the Clocktower table can link its existing player record on first sign-in.
"""
import os
from django.db import transaction
from authentik.core.models import Application, Group, User
from authentik.crypto.models import CertificateKeyPair
from authentik.flows.models import Flow
from authentik.policies.models import PolicyBinding
from authentik.providers.oauth2.models import OAuth2Provider, ScopeMapping
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPrivateKey

slug = "botc"
origin = "https://botc.decaneva.cloud"
operator = os.environ.get("DECANID_BOTC_OPERATOR", "decan0505")

with transaction.atomic():
    signing_key = next(key for key in CertificateKeyPair.objects.exclude(key_data="")
                       if isinstance(key.private_key, RSAPrivateKey))
    provider, _ = OAuth2Provider.objects.update_or_create(client_id=slug, defaults={
        "name": "Blood on the Clocktower table", "client_type": "public", "client_secret": "",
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
        "name": "Blood on the Clocktower table", "provider": provider, "meta_launch_url": origin, "meta_icon": origin + "/clock.svg",
        "policy_engine_mode": "any",
    })
    admins, _ = Group.objects.get_or_create(name="botc-admins", defaults={"is_superuser": False})
    users, _ = Group.objects.get_or_create(name="botc-users", defaults={"is_superuser": False})
    if admins.is_superuser or users.is_superuser:
        raise ValueError("Blood on the Clocktower table access groups must not grant Authentik superuser rights")
    if PolicyBinding.objects.filter(target=app).exclude(group__name__in=[admins.name, users.name]).exists():
        raise ValueError("Blood on the Clocktower table application has unrelated access bindings; reconcile before applying")
    for order, group in enumerate([admins, users], start=100):
        PolicyBinding.objects.update_or_create(target=app, group=group, defaults={
            "order": order, "enabled": True, "negate": False, "policy": None, "user": None,
        })
    person = User.objects.get(username=operator)
    person.groups.add(admins, users)
    if not person.attributes.get("email_verified"):
        person.attributes["email_verified"] = True
        person.save(update_fields=["attributes"])

print("Configured botc OIDC provider (strict callbacks, botc-admins/botc-users bindings).")
