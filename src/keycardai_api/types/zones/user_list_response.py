# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = [
    "UserListResponse",
    "Item",
    "ItemCredential",
    "ItemCredentialIamGoUserCredentialFederation",
    "ItemCredentialIamGoUserCredentialFederationProvider",
    "ItemCredentialIamGoUserCredentialFederationProviderMetadata",
    "ItemCredentialIamGoUserCredentialFederationProviderProtocols",
    "ItemCredentialIamGoUserCredentialFederationProviderProtocolsOauth2",
    "ItemCredentialIamGoUserCredentialFederationProviderProtocolsOauth2Jwks",
    "ItemCredentialIamGoUserCredentialFederationProviderProtocolsOauth2JwksKey",
    "ItemCredentialIamGoUserCredentialFederationProviderProtocolsOpenid",
    "ItemCredentialIamGoUserCredentialPassword",
    "ItemGroup",
    "ItemRoleAssignment",
    "ItemRoleAssignmentScope",
    "Pagination",
]


class ItemCredentialIamGoUserCredentialFederationProviderMetadata(BaseModel):
    """Provider metadata"""

    icon_url: Optional[str] = None
    """Icon URL"""


class ItemCredentialIamGoUserCredentialFederationProviderProtocolsOauth2JwksKey(BaseModel):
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


class ItemCredentialIamGoUserCredentialFederationProviderProtocolsOauth2Jwks(BaseModel):
    """
    Inline JSON Web Key Set (RFC 7517) used to verify the provider's tokens instead of fetching jwks_uri or discovery, for issuers Keycard can't reach, such as a local Kubernetes cluster. Mutually exclusive with jwks_uri. Keys stay trusted until removed, so add a rotated key before the issuer signs with it.
    """

    keys: List[ItemCredentialIamGoUserCredentialFederationProviderProtocolsOauth2JwksKey]


class ItemCredentialIamGoUserCredentialFederationProviderProtocolsOauth2(BaseModel):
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

    jwks: Optional[ItemCredentialIamGoUserCredentialFederationProviderProtocolsOauth2Jwks] = None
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


class ItemCredentialIamGoUserCredentialFederationProviderProtocolsOpenid(BaseModel):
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


class ItemCredentialIamGoUserCredentialFederationProviderProtocols(BaseModel):
    """Protocol-specific configuration"""

    oauth2: Optional[ItemCredentialIamGoUserCredentialFederationProviderProtocolsOauth2] = None
    """OAuth 2.0 protocol configuration"""

    openid: Optional[ItemCredentialIamGoUserCredentialFederationProviderProtocolsOpenid] = None
    """OpenID Connect protocol configuration"""


class ItemCredentialIamGoUserCredentialFederationProvider(BaseModel):
    """The identity provider backing this credential.

    Populated only when the provider expansion is requested (`expand[]=provider` on the user credentials list, or the deprecated `expand[]=credentials.provider` on users) and the credential references an existing provider.
    """

    id: str

    created_at: datetime

    identifier: str

    name: str

    organization_id: str

    owner_type: Literal["platform", "customer"]

    slug: str

    updated_at: datetime

    zone_id: str

    client_id: Optional[str] = None

    client_secret_set: Optional[bool] = None

    description: Optional[str] = None

    metadata: Optional[ItemCredentialIamGoUserCredentialFederationProviderMetadata] = None
    """Provider metadata"""

    protocols: Optional[ItemCredentialIamGoUserCredentialFederationProviderProtocols] = None
    """Protocol-specific configuration"""

    type: Optional[Literal["external", "keycard-vault", "keycard-sts"]] = None


class ItemCredentialIamGoUserCredentialFederation(BaseModel):
    """Federation credential: the user authenticates through an identity provider."""

    created_at: datetime
    """Entity creation timestamp"""

    provider_id: Optional[str] = None
    """ID of the identity provider backing this credential.

    `null` when the source provider has been deleted.
    """

    type: Literal["federation"]

    updated_at: datetime
    """Entity update timestamp"""

    issuer: Optional[str] = None
    """Issuer identifier of the identity provider."""

    provider: Optional[ItemCredentialIamGoUserCredentialFederationProvider] = None
    """The identity provider backing this credential.

    Populated only when the provider expansion is requested (`expand[]=provider` on
    the user credentials list, or the deprecated `expand[]=credentials.provider` on
    users) and the credential references an existing provider.
    """

    subject: Optional[str] = None
    """Subject identifier from the identity provider."""


class ItemCredentialIamGoUserCredentialPassword(BaseModel):
    """Password credential: the user authenticates with email and password.

    The email lives on the user.
    """

    created_at: datetime
    """Entity creation timestamp"""

    type: Literal["password"]

    updated_at: datetime
    """Entity update timestamp"""


ItemCredential: TypeAlias = Union[
    ItemCredentialIamGoUserCredentialFederation, ItemCredentialIamGoUserCredentialPassword
]


class ItemGroup(BaseModel):
    """A group a user belongs to within a zone."""

    id: str
    """Unique identifier of the group"""

    external: bool
    """Whether the group is synced from an external directory.

    When true the group is directory-owned and its membership is read-only; when
    false it is managed in Keycard.
    """

    external_issuer: Optional[str] = None
    """Issuer of the external directory the group was synced from.

    `null` for groups managed in Keycard. Read-only: set by external sync, never by
    the caller.
    """

    identifier: str
    """Zone-unique slug that policy rules match on."""

    name: str
    """Human-readable group name"""


class ItemRoleAssignmentScope(BaseModel):
    """
    The resource this grant is scoped to, or null when the grant is unscoped (applies to the owning zone itself).
    """

    id: str
    """The ID of the scoped resource."""

    type: str
    """The kind of resource this grant is scoped to (e.g. `zone`)."""


class ItemRoleAssignment(BaseModel):
    """A role granted to a user within a zone."""

    role_id: str
    """ID of the assigned role"""

    role_identifier: str
    """
    Role identifier: a lowercase slug (letters and digits separated by single
    hyphens or underscores), unique per owner type within a zone. Role identifiers
    surface in policy evaluation, so the slug restriction keeps them unambiguous in
    policy text.
    """

    role_owner_type: Literal["platform", "customer"]
    """Owner type of the granted role.

    Disambiguates roles that share an identifier across owner types.
    """

    scope: Optional[ItemRoleAssignmentScope] = None
    """
    The resource this grant is scoped to, or null when the grant is unscoped
    (applies to the owning zone itself).
    """

    source: Literal["user", "group"]
    """
    The principal that holds this grant: `user` when assigned directly to the user,
    or `group` when inherited through group membership.
    """

    group_id: Optional[str] = None
    """ID of the group this grant is inherited from.

    Present only when `source` is `group`.
    """


class Item(BaseModel):
    """An authenticated user entity"""

    id: str
    """Unique identifier of the user"""

    created_at: datetime
    """Entity creation timestamp"""

    email: str
    """Email address of the user"""

    email_verified: bool
    """Whether the email address has been verified"""

    external: bool
    """Whether the user is synced from an external directory over SCIM.

    When true the user is directory-owned: `status` cannot be changed and the user
    cannot be deleted through this API while the zone has `external_sync_enabled`
    set.
    """

    identifier: str
    """Zone-scoped user identifier.

    Defaults to the user's Keycard ID. When the provider has user_identifier_claim
    configured, the value is set from that claim at user creation time.
    """

    organization_id: str
    """Organization that owns this user"""

    status: Literal["active", "disabled"]
    """Status of the user. Disabled users cannot authenticate."""

    updated_at: datetime
    """Entity update timestamp"""

    zone_id: str
    """Zone this user belongs to"""

    authenticated_at: Optional[str] = None
    """Date when the user was last authenticated"""

    credentials: Optional[List[ItemCredential]] = None
    """
    Deprecated: read a user's credentials from
    `GET /zones/{zoneId}/users/{id}/credentials` instead. Authentication credentials
    for this user. Returned by the list and single-user GET endpoints when
    `expand[]=credentials` or `expand[]=credentials.provider` is set. The latter
    also inlines the identity provider on federation credentials when available.
    """

    grant_count: Optional[int] = None
    """Delegated-grant count for this user.

    Populated only when `expand[]=grant_count` is set on the listing endpoint.
    """

    groups: Optional[List[ItemGroup]] = None
    """Groups this user belongs to within the zone.

    Populated only when `expand[]=groups` is set on the listing endpoint.
    """

    issuer: Optional[str] = None
    """Issuer identifier of the identity provider"""

    provider_id: Optional[str] = None
    """Reference to the identity provider.

    This field is undefined when the source identity provider is deleted but the
    user is not deleted.
    """

    role_assignments: Optional[List[ItemRoleAssignment]] = None
    """Role grants for this user within the zone.

    Populated only when `expand[]=role-assignments` is set on the listing endpoint.
    """

    session_count: Optional[int] = None
    """Session count for this user.

    Populated only when `expand[]=session_count` is set on the listing endpoint.
    """

    subject: Optional[str] = None
    """Subject identifier from the identity provider"""


class Pagination(BaseModel):
    """Cursor-based pagination metadata returned alongside a list of results"""

    after_cursor: Optional[str] = None
    """An opaque cursor used for paginating through a list of results"""

    before_cursor: Optional[str] = None
    """An opaque cursor used for paginating through a list of results"""

    total_count: Optional[int] = None
    """Total number of items across all pages.

    Only present when the request includes ?expand[]=total_count.
    """


class UserListResponse(BaseModel):
    items: List[Item]

    pagination: Pagination
    """Cursor-based pagination metadata returned alongside a list of results"""
