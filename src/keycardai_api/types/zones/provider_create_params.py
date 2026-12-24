# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr

__all__ = [
    "ProviderCreateParams",
    "Metadata",
    "Protocols",
    "ProtocolsOauth2",
    "ProtocolsOauth2Jwks",
    "ProtocolsOauth2JwksKey",
    "ProtocolsOpenid",
]


class ProviderCreateParams(TypedDict, total=False):
    identifier: Required[str]
    """User specified identifier, unique within the zone.

    Must not contain HTML tags (e.g. `<script>`, `<div>`) or control characters.
    """

    name: Required[str]
    """Human-readable name.

    Must not contain HTML tags (e.g. `<script>`, `<div>`) or control characters.
    """

    client_id: str
    """OAuth 2.0 client identifier"""

    client_secret: str
    """OAuth 2.0 client secret (will be encrypted and stored securely)"""

    description: Optional[str]
    """Human-readable description.

    Must not contain HTML tags (e.g. `<script>`, `<div>`) or control characters.
    """

    metadata: Metadata
    """Provider metadata"""

    protocols: Protocols
    """Protocol-specific configuration for provider creation"""


class Metadata(TypedDict, total=False):
    """Provider metadata"""

    icon_url: str
    """Icon URL"""


class ProtocolsOauth2JwksKey(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    """A public JSON Web Key (RFC 7517).

    Members beyond those listed, such as n and e, or crv, x and y, are kept as given. Private key material is rejected.
    """

    kid: Required[str]
    """Key ID, unique within the set."""

    kty: Required[str]
    """Key type: "RSA", or "EC" on P-256, P-384 or P-521."""

    alg: str
    """
    Algorithm the key verifies: RS256 for RSA, ES256, ES384 or ES512 for EC on the
    matching curve.
    """

    use: str
    """Public key use. Must be "sig" when set."""


class ProtocolsOauth2Jwks(TypedDict, total=False):
    """
    Inline JSON Web Key Set (RFC 7517) used to verify the provider's tokens instead of fetching jwks_uri or discovery, for issuers Keycard can't reach, such as a local Kubernetes cluster. Mutually exclusive with jwks_uri. Keys stay trusted until removed, so add a rotated key before the issuer signs with it.
    """

    keys: Required[Iterable[ProtocolsOauth2JwksKey]]


class ProtocolsOauth2(TypedDict, total=False):
    """OAuth 2.0 protocol configuration for provider creation"""

    authorization_endpoint: str

    authorization_parameters: Dict[str, str]
    """Custom query parameters appended to authorization redirect URLs.

    Use for non-standard providers (e.g. Google prompt=consent,
    access_type=offline).
    """

    authorization_resource_enabled: bool
    """Whether to include the resource parameter in authorization requests."""

    authorization_resource_parameter: str
    """The resource parameter value to include in authorization requests.

    Defaults to "resource" when authorization_resource_enabled is true.
    """

    code_challenge_methods_supported: SequenceNotStr[str]

    issuer: str
    """OIDC issuer URL for discovery and token validation.

    When omitted, the provider identifier is used as the issuer. New clients should
    always set this explicitly.
    """

    jwks: Optional[ProtocolsOauth2Jwks]
    """
    Inline JSON Web Key Set (RFC 7517) used to verify the provider's tokens instead
    of fetching jwks_uri or discovery, for issuers Keycard can't reach, such as a
    local Kubernetes cluster. Mutually exclusive with jwks_uri. Keys stay trusted
    until removed, so add a rotated key before the issuer signs with it.
    """

    jwks_uri: str

    registration_endpoint: str

    scope_parameter: str
    """The query parameter name for scopes in authorization requests.

    Defaults to "scope". Slack v2 uses "user_scope".
    """

    scope_separator: str
    """The separator character for scope values.

    Defaults to " " (space). Slack v2 uses ",".
    """

    scopes_supported: SequenceNotStr[str]

    token_endpoint: str

    token_endpoint_auth_methods_supported: List[
        Literal[
            "none",
            "client_secret_post",
            "client_secret_basic",
            "client_secret_jwt",
            "private_key_jwt",
            "tls_client_auth",
            "self_signed_tls_client_auth",
        ]
    ]
    """Client authentication methods supported by the token endpoint."""

    token_response_access_token_pointer: str
    """Dot-separated path to the access token in the token response body.

    Defaults to "access_token". Slack v2 uses "authed_user.access_token".
    """


class ProtocolsOpenid(TypedDict, total=False):
    """OpenID Connect protocol configuration for provider creation"""

    scopes: SequenceNotStr[str]
    """Additional OIDC scopes to request from this provider during authentication (e.g.

    "groups"). Merged with the default scopes (openid, profile, email).
    """

    single_logout_enabled: bool
    """
    When true, logging out of the zone propagates the logout to this provider's
    end_session_endpoint (RP-initiated logout). Defaults to false.
    """

    user_identifier_claim: str
    """
    Name of a top-level string claim in this provider's ID Token to use as the user
    identifier on user creation. When not set, the user's Keycard ID is used.
    """

    userinfo_endpoint: str


class Protocols(TypedDict, total=False):
    """Protocol-specific configuration for provider creation"""

    oauth2: ProtocolsOauth2
    """OAuth 2.0 protocol configuration for provider creation"""

    openid: ProtocolsOpenid
    """OpenID Connect protocol configuration for provider creation"""
