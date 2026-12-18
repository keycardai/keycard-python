# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "Provider",
    "Metadata",
    "Protocols",
    "ProtocolsOauth2",
    "ProtocolsOauth2Jwks",
    "ProtocolsOauth2JwksKey",
    "ProtocolsOpenid",
]


class Metadata(BaseModel):
    """Provider metadata"""

    icon_url: Optional[str] = None
    """Icon URL"""


class ProtocolsOauth2JwksKey(BaseModel):
    """A public JSON Web Key (RFC 7517).

    Members beyond those listed, such as n and e, or crv, x and y, are kept as given. Private key material is rejected.
    """

    kid: str
    """Key ID, unique within the set."""

    kty: str
    """Key type: "RSA", or "EC" on P-256, P-384 or P-521."""

    alg: Optional[str] = None
    """
    Algorithm the key verifies: RS256 for RSA, ES256, ES384 or ES512 for EC on the
    matching curve.
    """

    use: Optional[str] = None
    """Public key use. Must be "sig" when set."""

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]


class ProtocolsOauth2Jwks(BaseModel):
    """
    Inline JSON Web Key Set (RFC 7517) used to verify the provider's tokens instead of fetching jwks_uri or discovery, for issuers Keycard can't reach, such as a local Kubernetes cluster. Mutually exclusive with jwks_uri. Keys stay trusted until removed, so add a rotated key before the issuer signs with it.
    """

    keys: List[ProtocolsOauth2JwksKey]


class ProtocolsOauth2(BaseModel):
    """OAuth 2.0 protocol configuration"""

    issuer: str
    """OIDC issuer URL used for discovery and token validation."""

    authorization_endpoint: Optional[str] = None

    authorization_parameters: Optional[Dict[str, str]] = None
    """Custom query parameters appended to authorization redirect URLs.

    Use for non-standard providers (e.g. Google prompt=consent,
    access_type=offline).
    """

    authorization_resource_enabled: Optional[bool] = None
    """Whether to include the resource parameter in authorization requests."""

    authorization_resource_parameter: Optional[str] = None
    """The resource parameter value to include in authorization requests.

    Defaults to "resource" when authorization_resource_enabled is true.
    """

    code_challenge_methods_supported: Optional[List[str]] = None

    jwks: Optional[ProtocolsOauth2Jwks] = None
    """
    Inline JSON Web Key Set (RFC 7517) used to verify the provider's tokens instead
    of fetching jwks_uri or discovery, for issuers Keycard can't reach, such as a
    local Kubernetes cluster. Mutually exclusive with jwks_uri. Keys stay trusted
    until removed, so add a rotated key before the issuer signs with it.
    """

    jwks_uri: Optional[str] = None

    registration_endpoint: Optional[str] = None

    scope_parameter: Optional[str] = None
    """The query parameter name for scopes in authorization requests.

    Defaults to "scope". Slack v2 uses "user_scope".
    """

    scope_separator: Optional[str] = None
    """The separator character for scope values.

    Defaults to " " (space). Slack v2 uses ",".
    """

    scopes_supported: Optional[List[str]] = None

    token_endpoint: Optional[str] = None

    token_endpoint_auth_methods_supported: Optional[List[str]] = None
    """Client authentication methods supported by the token endpoint."""

    token_response_access_token_pointer: Optional[str] = None
    """Dot-separated path to the access token in the token response body.

    Defaults to "access_token". Slack v2 uses "authed_user.access_token".
    """


class ProtocolsOpenid(BaseModel):
    """OpenID Connect protocol configuration"""

    scopes: Optional[List[str]] = None
    """Additional OIDC scopes to request from this provider during authentication (e.g.

    "groups"). Merged with the default scopes (openid, profile, email).
    """

    single_logout_enabled: Optional[bool] = None
    """
    When true, logging out of the zone propagates the logout to this provider's
    end_session_endpoint (RP-initiated logout). Defaults to false.
    """

    user_identifier_claim: Optional[str] = None
    """
    Name of a top-level string claim in this provider's ID Token to use as the user
    identifier on user creation. When not set, the user's Keycard ID is used.
    """

    userinfo_endpoint: Optional[str] = None


class Protocols(BaseModel):
    """Protocol-specific configuration"""

    oauth2: Optional[ProtocolsOauth2] = None
    """OAuth 2.0 protocol configuration"""

    openid: Optional[ProtocolsOpenid] = None
    """OpenID Connect protocol configuration"""


class Provider(BaseModel):
    """
    A Provider is a system that supplies access to Resources and allows actors (Users or Applications) to authenticate.
    """

    id: str
    """Unique identifier of the provider"""

    created_at: datetime
    """Entity creation timestamp"""

    identifier: str
    """User specified identifier, unique within the zone"""

    name: str
    """Human-readable name"""

    organization_id: str
    """Organization that owns this provider"""

    owner_type: Literal["platform", "customer"]
    """Who owns this provider. Platform-owned providers cannot be modified via API."""

    slug: str
    """URL-safe identifier, unique within the zone"""

    updated_at: datetime
    """Entity update timestamp"""

    zone_id: str
    """Zone this provider belongs to"""

    client_id: Optional[str] = None
    """OAuth 2.0 client identifier"""

    client_secret_set: Optional[bool] = None
    """Indicates whether a client secret is configured"""

    description: Optional[str] = None
    """Human-readable description"""

    metadata: Optional[Metadata] = None
    """Provider metadata"""

    protocols: Optional[Protocols] = None
    """Protocol-specific configuration"""

    type: Optional[Literal["external", "keycard-vault", "keycard-sts"]] = None
