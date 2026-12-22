# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = [
    "ProviderUpdateParams",
    "Metadata",
    "Protocols",
    "ProtocolsOauth2",
    "ProtocolsOauth2Jwks",
    "ProtocolsOauth2JwksKey",
    "ProtocolsOpenid",
]


class ProviderUpdateParams(TypedDict, total=False):
    zone_id: Required[Annotated[str, PropertyInfo(alias="zoneId")]]

    client_id: Optional[str]
    """OAuth 2.0 client identifier. Set to null to remove."""

    client_secret: Optional[str]
    """OAuth 2.0 client secret (will be encrypted and stored securely).

    Set to null to remove.
    """

    description: Optional[str]
    """Human-readable description.

    Must not contain HTML tags (e.g. `<script>`, `<div>`) or control characters.
    """

    identifier: str
    """User specified identifier, unique within the zone.

    Must not contain HTML tags (e.g. `<script>`, `<div>`) or control characters.
    """

    metadata: Optional[Metadata]
    """Provider metadata. Set to null to remove all metadata."""

    name: str
    """Human-readable name.

    Must not contain HTML tags (e.g. `<script>`, `<div>`) or control characters.
    """

    protocols: Optional[Protocols]
    """Protocol-specific configuration. Set to null to remove all protocols."""


class Metadata(TypedDict, total=False):
    """Provider metadata. Set to null to remove all metadata."""

    icon_url: Optional[str]
    """Icon URL (set to null to unset)"""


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
    """OAuth 2.0 protocol configuration. Set to null to remove all OAuth2 config."""

    authorization_endpoint: Optional[str]

    authorization_parameters: Optional[Dict[str, str]]
    """Custom query parameters appended to authorization redirect URLs.

    Set to null to unset.
    """

    authorization_resource_enabled: Optional[bool]
    """Whether to include the resource parameter in authorization requests.

    Set to null to unset.
    """

    authorization_resource_parameter: Optional[str]
    """The resource parameter value to include in authorization requests.

    Defaults to "resource" when authorization_resource_enabled is true. Set to null
    to unset.
    """

    code_challenge_methods_supported: Optional[SequenceNotStr[str]]

    issuer: str
    """OIDC issuer URL for discovery and token validation. Cannot be set to null."""

    jwks: Optional[ProtocolsOauth2Jwks]
    """
    Inline JSON Web Key Set (RFC 7517) used to verify the provider's tokens instead
    of fetching jwks_uri or discovery, for issuers Keycard can't reach, such as a
    local Kubernetes cluster. Mutually exclusive with jwks_uri. Keys stay trusted
    until removed, so add a rotated key before the issuer signs with it.
    """

    jwks_uri: Optional[str]

    registration_endpoint: Optional[str]

    scope_parameter: Optional[str]
    """The query parameter name for scopes in authorization requests.

    Defaults to "scope". Set to null to unset.
    """

    scope_separator: Optional[str]
    """The separator character for scope values.

    Defaults to " " (space). Set to null to unset.
    """

    scopes_supported: Optional[SequenceNotStr[str]]

    token_endpoint: Optional[str]

    token_endpoint_auth_methods_supported: Optional[
        List[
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
    ]
    """Client authentication methods supported by the token endpoint."""

    token_response_access_token_pointer: Optional[str]
    """Dot-separated path to the access token in the token response body.

    Defaults to "access_token". Set to null to unset.
    """


class ProtocolsOpenid(TypedDict, total=False):
    """OpenID Connect protocol configuration. Set to null to remove all OpenID config."""

    scopes: Optional[SequenceNotStr[str]]
    """Additional OIDC scopes to request from this provider during authentication (e.g.

    "groups"). Merged with the default scopes (openid, profile, email). Set to null
    to clear.
    """

    single_logout_enabled: Optional[bool]
    """
    When true, logging out of the zone propagates the logout to this provider's
    end_session_endpoint (RP-initiated logout). Defaults to false.
    """

    user_identifier_claim: Optional[str]
    """
    Name of a top-level string claim in this provider's ID Token to use as the user
    identifier on user creation. Set to null to revert to default. Changing this
    value does not affect existing users.
    """

    userinfo_endpoint: Optional[str]


class Protocols(TypedDict, total=False):
    """Protocol-specific configuration. Set to null to remove all protocols."""

    oauth2: Optional[ProtocolsOauth2]
    """OAuth 2.0 protocol configuration. Set to null to remove all OAuth2 config."""

    openid: Optional[ProtocolsOpenid]
    """OpenID Connect protocol configuration. Set to null to remove all OpenID config."""
