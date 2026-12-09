# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from pydantic import Field as FieldInfo

from ...._utils import PropertyInfo
from ..metadata import Metadata
from ..provider import Provider
from ...._models import BaseModel
from ..application import Application

__all__ = [
    "Resource",
    "CredentialPlacement",
    "CredentialPlacementIamResourceAPIKeyPlacement",
    "CredentialPlacementIamResourcePasswordPlacement",
    "CredentialPlacementIamResourcePasswordPlacementPassword",
    "CredentialPlacementIamResourcePasswordPlacementUsername",
]


class CredentialPlacementIamResourceAPIKeyPlacement(BaseModel):
    """How a client presents an API key.

    Token exchange returns it as `method` with the `Keycard-API-Key` token type, and leaves out `type`. A request with any other member fails with a 400.
    """

    in_: Literal["header", "query", "cookie", "scheme"] = FieldInfo(alias="in")
    """Where the client presents the key.

    `header`, `query` and `cookie` send it under `name`. `scheme` sends
    `Authorization: <name> <key>`. `query` is a last resort, because URLs end up in
    logs.
    """

    name: str
    """
    The name of the header, query parameter, cookie or authentication scheme, as an
    RFC 9110 `token` (§5.6.2): letters, digits and the symbols ! # $ % & ' \\** + - .
    ^ \\__ | ~ and the backtick. Header names (RFC 9110 §5.1), authentication schemes
    (§11.1) and cookie names (RFC 6265 §4.1.1) are tokens by definition. A query
    parameter name has no grammar of its own (RFC 3986 §3.4), so IAM holds it to the
    same set. Clients percent-encode it like any query parameter name. With
    `in: header`, it cannot be a header the client or a proxy sets itself: a
    forbidden request header of the Fetch standard, such as `Host`,
    `Content-Length`, `Cookie` or `Origin`, or a name starting `Proxy-` or `Sec-`,
    nor `Forwarded` or a name starting `X-Forwarded-`. Names match in any case.
    """

    type: Literal["keycard-api-key"]
    """Token exchange issues the key as `Keycard-API-Key`."""

    scheme_parameter: Optional[str] = None
    """
    Only with `in: scheme`: the parameter that holds the key, sent as
    `Authorization: <name> <scheme_parameter>=<key>`. An authentication parameter
    name, so an RFC 9110 `token` (§11.2).
    """


class CredentialPlacementIamResourcePasswordPlacementPassword(BaseModel):
    """Where a client presents one value of a username and password.

    A request with any other member fails with a 400.
    """

    in_: Literal["header", "query"] = FieldInfo(alias="in")
    """Where the client presents the value."""

    name: str
    """The name of the header or query parameter, as an RFC 9110 `token` (§5.6.2).

    Header names are tokens by definition (§5.1). A query parameter name has no
    grammar of its own (RFC 3986 §3.4), so IAM holds it to the same set. Clients
    percent-encode it like any query parameter name. With `in: header`, it cannot be
    a header the client or a proxy sets itself: a forbidden request header of the
    Fetch standard, such as `Host`, `Content-Length`, `Cookie` or `Origin`, or a
    name starting `Proxy-` or `Sec-`, nor `Forwarded` or a name starting
    `X-Forwarded-`. Names match in any case.
    """


class CredentialPlacementIamResourcePasswordPlacementUsername(BaseModel):
    """Where a client presents one value of a username and password.

    A request with any other member fails with a 400.
    """

    in_: Literal["header", "query"] = FieldInfo(alias="in")
    """Where the client presents the value."""

    name: str
    """The name of the header or query parameter, as an RFC 9110 `token` (§5.6.2).

    Header names are tokens by definition (§5.1). A query parameter name has no
    grammar of its own (RFC 3986 §3.4), so IAM holds it to the same set. Clients
    percent-encode it like any query parameter name. With `in: header`, it cannot be
    a header the client or a proxy sets itself: a forbidden request header of the
    Fetch standard, such as `Host`, `Content-Length`, `Cookie` or `Origin`, or a
    name starting `Proxy-` or `Sec-`, nor `Forwarded` or a name starting
    `X-Forwarded-`. Names match in any case.
    """


class CredentialPlacementIamResourcePasswordPlacement(BaseModel):
    """
    How a client presents each value of a username and password, such as a client ID and secret. Token exchange returns it as `method` with the `Keycard-Password` token type, and leaves out `type`. The two values must not share an `in` and a `name`, ignoring case in `name`. A request with any other member fails with a 400.
    """

    password: CredentialPlacementIamResourcePasswordPlacementPassword
    """Where a client presents one value of a username and password.

    A request with any other member fails with a 400.
    """

    type: Literal["keycard-password"]
    """Token exchange issues the username and password as `Keycard-Password`."""

    username: CredentialPlacementIamResourcePasswordPlacementUsername
    """Where a client presents one value of a username and password.

    A request with any other member fails with a 400.
    """


CredentialPlacement: TypeAlias = Annotated[
    Union[CredentialPlacementIamResourceAPIKeyPlacement, CredentialPlacementIamResourcePasswordPlacement, None],
    PropertyInfo(discriminator="type"),
]


class Resource(BaseModel):
    """A Resource is a system that exposes protected information or functionality.

    It requires authentication of the requesting actor, which may be a user or application, before allowing access.
    """

    id: str
    """Unique identifier of the resource"""

    application_type: Literal["native", "web"]
    """The expected type of client for this credential.

    Native clients must use localhost URLs for redirect_uris or URIs with custom
    schemes. Web clients must use https URLs and must not use localhost as the
    hostname.
    """

    created_at: datetime
    """Entity creation timestamp"""

    credential_placement: Optional[CredentialPlacement] = None
    """
    How the resource's API takes a vault credential that cannot go out as `Bearer`
    or `Basic`. `type` is `keycard-api-key` for an API key or `keycard-password` for
    a username and password. Token exchange reads it only when the resource's
    credential provider has type `keycard-vault`. Without it, the credential
    provider or the vault secret's type decides the token type.
    """

    identifier: str
    """User specified identifier, unique within the zone"""

    jwt_typ: Optional[Literal["at+jwt", "JWT"]] = None
    """JWT header type for credentials minted by the zone issuer.

    Null uses the default (at+jwt).
    """

    name: str
    """Human-readable name"""

    organization_id: str
    """Organization that owns this resource"""

    owner_type: Literal["platform", "customer"]
    """Who owns this resource. Platform-owned resources cannot be modified via API."""

    prefix: bool
    """
    When true, the resource identifier is treated as a URI prefix, protecting all
    URLs that share the identifier as a prefix at path/query/fragment boundaries.
    Protocol and hostname must match exactly. When multiple prefix resources satisfy
    an identifier query, the resource with the longest prefix is matched.
    """

    slug: str
    """URL-safe identifier, unique within the zone"""

    updated_at: datetime
    """Entity update timestamp"""

    zone_id: str
    """Zone this resource belongs to"""

    application: Optional[Application] = None
    """
    An Application is a software system with an associated identity that can access
    Resources. It may act on its own behalf (machine-to-machine) or on behalf of a
    user (delegated access).
    """

    application_id: Optional[str] = None
    """ID of the application that provides this resource"""

    credential_lifetime_seconds: Optional[int] = None
    """Credential lifetime override in seconds.

    When set, overrides the default credential lifetime for this resource. When
    absent, the default from the provider or zone is used.
    """

    credential_provider: Optional[Provider] = None
    """
    A Provider is a system that supplies access to Resources and allows actors
    (Users or Applications) to authenticate.
    """

    credential_provider_id: Optional[str] = None
    """ID of the credential provider for this resource"""

    description: Optional[str] = None
    """Human-readable description"""

    metadata: Optional[Metadata] = None
    """Entity metadata"""

    scopes: Optional[List[str]] = None
    """Scopes supported by the resource"""

    when_accessing: Optional[List[str]] = None
    """List of resource IDs that, when accessed, make this dependency available.

    Only present when this resource is returned as a dependency.
    """
