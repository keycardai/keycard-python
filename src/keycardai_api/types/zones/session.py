# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from .provider import Provider
from ..._models import BaseModel
from .user_agent import UserAgent
from .application import Application

__all__ = [
    "Session",
    "IamUserSessionType",
    "IamUserSessionTypeMetadata",
    "IamUserSessionTypeUser",
    "IamUserSessionTypeUserCredential",
    "IamUserSessionTypeUserCredentialIamUserCredentialFederation",
    "IamUserSessionTypeUserCredentialIamUserCredentialPassword",
    "IamUserSessionTypeUserGroup",
    "IamUserSessionTypeUserRoleAssignment",
    "IamUserSessionTypeUserRoleAssignmentScope",
    "IamApplicationSessionType",
    "IamApplicationSessionTypeMetadata",
]


class IamUserSessionTypeMetadata(BaseModel):
    """Session metadata"""

    name: str
    """Name of the initiating application or user agent"""


class IamUserSessionTypeUserCredentialIamUserCredentialFederation(BaseModel):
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


class IamUserSessionTypeUserCredentialIamUserCredentialPassword(BaseModel):
    """Password credential: the user authenticates with email and password.

    The email lives on the user.
    """

    created_at: datetime
    """Entity creation timestamp"""

    type: Literal["password"]

    updated_at: datetime
    """Entity update timestamp"""


IamUserSessionTypeUserCredential: TypeAlias = Union[
    IamUserSessionTypeUserCredentialIamUserCredentialFederation,
    IamUserSessionTypeUserCredentialIamUserCredentialPassword,
]


class IamUserSessionTypeUserGroup(BaseModel):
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


class IamUserSessionTypeUserRoleAssignmentScope(BaseModel):
    """
    The resource this grant is scoped to, or null when the grant is unscoped (applies to the owning zone itself).
    """

    id: str
    """The ID of the scoped resource."""

    type: str
    """The kind of resource this grant is scoped to (e.g. `zone`)."""


class IamUserSessionTypeUserRoleAssignment(BaseModel):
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

    scope: Optional[IamUserSessionTypeUserRoleAssignmentScope] = None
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


class IamUserSessionTypeUser(BaseModel):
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

    credentials: Optional[List[IamUserSessionTypeUserCredential]] = None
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

    groups: Optional[List[IamUserSessionTypeUserGroup]] = None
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

    role_assignments: Optional[List[IamUserSessionTypeUserRoleAssignment]] = None
    """Role grants for this user within the zone.

    Populated only when `expand[]=role-assignments` is set on the listing endpoint.
    """

    session_count: Optional[int] = None
    """Session count for this user.

    Populated only when `expand[]=session_count` is set on the listing endpoint.
    """

    subject: Optional[str] = None
    """Subject identifier from the identity provider"""


class IamUserSessionType(BaseModel):
    """User session type-specific fields"""

    session_type: Literal["user"]

    user_id: str
    """User ID"""

    id: Optional[str] = None
    """Session ID"""

    active: Optional[bool] = None
    """Whether the session is currently active (deprecated - use status instead)"""

    application: Optional[Application] = None
    """
    An Application is a software system with an associated identity that can access
    Resources. It may act on its own behalf (machine-to-machine) or on behalf of a
    user (delegated access).
    """

    application_id: Optional[str] = None
    """Application ID that initiated this session"""

    authenticated_at: Optional[datetime] = None
    """Date when the session was authenticated"""

    background: Optional[bool] = None
    """Whether the session has background access"""

    created_at: Optional[datetime] = None
    """Entity creation timestamp"""

    expires_at: Optional[datetime] = None
    """Date when session expires"""

    issuer: Optional[str] = None
    """Issuer URL from IdP"""

    metadata: Optional[IamUserSessionTypeMetadata] = None
    """Session metadata"""

    organization_id: Optional[str] = None
    """Organization that owns this session"""

    parent_id: Optional[str] = None
    """Parent session ID for hierarchical sessions (user sessions only).

    When null, this is a web session - a top-level session initiated directly by a
    user. When set, this is a child session derived from the parent, used for token
    refresh or delegation. Application sessions cannot have parents.
    """

    provider_id: Optional[str] = None
    """Provider ID"""

    session_data: Optional[Dict[str, object]] = None
    """
    Session claims data (ID token claims for users, application claims for
    applications)
    """

    status: Optional[Literal["active", "expired", "revoked"]] = None

    subject: Optional[str] = None
    """Subject claim from IdP"""

    updated_at: Optional[datetime] = None
    """Entity update timestamp"""

    user: Optional[IamUserSessionTypeUser] = None
    """An authenticated user entity"""

    user_agent: Optional[UserAgent] = None
    """
    A User Agent represents a user agent (browser, desktop app, CLI tool) that can
    initiate user sessions via OAuth 2.0 Dynamic Client Registration.
    """

    user_agent_id: Optional[str] = None
    """User agent ID (browser/client) that initiated this session"""

    zone_id: Optional[str] = None
    """Zone this session belongs to"""


class IamApplicationSessionTypeMetadata(BaseModel):
    """Session metadata"""

    name: str
    """Name of the initiating application or user agent"""


class IamApplicationSessionType(BaseModel):
    """Application session type-specific fields"""

    application_id: str
    """Application ID that initiated this session"""

    issuer: str
    """Issuer URL from IdP"""

    provider_id: str
    """Provider ID"""

    session_type: Literal["application"]

    subject: str
    """Subject claim from IdP"""

    id: Optional[str] = None
    """Session ID"""

    active: Optional[bool] = None
    """Whether the session is currently active (deprecated - use status instead)"""

    application: Optional[Application] = None
    """
    An Application is a software system with an associated identity that can access
    Resources. It may act on its own behalf (machine-to-machine) or on behalf of a
    user (delegated access).
    """

    authenticated_at: Optional[datetime] = None
    """Date when the session was authenticated"""

    background: Optional[bool] = None
    """Whether the session has background access"""

    created_at: Optional[datetime] = None
    """Entity creation timestamp"""

    expires_at: Optional[datetime] = None
    """Date when session expires"""

    metadata: Optional[IamApplicationSessionTypeMetadata] = None
    """Session metadata"""

    organization_id: Optional[str] = None
    """Organization that owns this session"""

    session_data: Optional[Dict[str, object]] = None
    """
    Session claims data (ID token claims for users, application claims for
    applications)
    """

    status: Optional[Literal["active", "expired", "revoked"]] = None

    updated_at: Optional[datetime] = None
    """Entity update timestamp"""

    zone_id: Optional[str] = None
    """Zone this session belongs to"""


Session: TypeAlias = Union[IamUserSessionType, IamApplicationSessionType]
