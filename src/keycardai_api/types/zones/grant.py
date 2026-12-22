# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from .provider import Provider
from ..._models import BaseModel
from .applications.resource import Resource

__all__ = [
    "Grant",
    "User",
    "UserCredential",
    "UserCredentialIamUserCredentialFederation",
    "UserCredentialIamUserCredentialPassword",
    "UserGroup",
    "UserRoleAssignment",
    "UserRoleAssignmentScope",
]


class UserCredentialIamUserCredentialFederation(BaseModel):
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

    provider: Optional[Provider] = None
    """
    A Provider is a system that supplies access to Resources and allows actors
    (Users or Applications) to authenticate.
    """

    subject: Optional[str] = None
    """Subject identifier from the identity provider."""


class UserCredentialIamUserCredentialPassword(BaseModel):
    """Password credential: the user authenticates with email and password.

    The email lives on the user.
    """

    created_at: datetime
    """Entity creation timestamp"""

    type: Literal["password"]

    updated_at: datetime
    """Entity update timestamp"""


UserCredential: TypeAlias = Union[UserCredentialIamUserCredentialFederation, UserCredentialIamUserCredentialPassword]


class UserGroup(BaseModel):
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


class UserRoleAssignmentScope(BaseModel):
    """
    The resource this grant is scoped to, or null when the grant is unscoped (applies to the owning zone itself).
    """

    id: str
    """The ID of the scoped resource."""

    type: str
    """The kind of resource this grant is scoped to (e.g. `zone`)."""


class UserRoleAssignment(BaseModel):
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

    scope: Optional[UserRoleAssignmentScope] = None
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


class User(BaseModel):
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

    credentials: Optional[List[UserCredential]] = None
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

    groups: Optional[List[UserGroup]] = None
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

    role_assignments: Optional[List[UserRoleAssignment]] = None
    """Role grants for this user within the zone.

    Populated only when `expand[]=role-assignments` is set on the listing endpoint.
    """

    session_count: Optional[int] = None
    """Session count for this user.

    Populated only when `expand[]=session_count` is set on the listing endpoint.
    """

    subject: Optional[str] = None
    """Subject identifier from the identity provider"""


class Grant(BaseModel):
    """User authorization for a resource to be accessed on their behalf.

    The grant links the user, resource, and the provider that issued the grant.
    """

    id: str
    """Unique identifier of the delegated grant"""

    created_at: datetime
    """Entity creation timestamp"""

    expires_at: datetime
    """Date when grant expires"""

    organization_id: str
    """Organization that owns this grant"""

    provider_id: str
    """ID of the provider that issued this grant"""

    refresh_token_set: bool
    """Indicates whether a refresh token is stored for this grant.

    Grants with refresh tokens can be refreshed even after access token expiration.
    """

    resource_id: str
    """ID of resource receiving grant"""

    scopes: List[str]
    """Granted OAuth scopes"""

    status: Literal["active", "expired", "revoked"]

    updated_at: datetime
    """Entity update timestamp"""

    user_id: str
    """Reference to the user granting permission"""

    zone_id: str
    """Zone this grant belongs to"""

    active: Optional[bool] = None
    """Whether the grant is currently active (deprecated - use status instead)"""

    provider: Optional[Provider] = None
    """
    A Provider is a system that supplies access to Resources and allows actors
    (Users or Applications) to authenticate.
    """

    refreshed_at: Optional[datetime] = None
    """Timestamp when this grant's tokens were last refreshed.

    Omitted if grant was never refreshed.
    """

    resource: Optional[Resource] = None
    """A Resource is a system that exposes protected information or functionality.

    It requires authentication of the requesting actor, which may be a user or
    application, before allowing access.
    """

    user: Optional[User] = None
    """An authenticated user entity"""
