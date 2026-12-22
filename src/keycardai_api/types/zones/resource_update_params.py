# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo
from .metadata_update_param import MetadataUpdateParam

__all__ = [
    "ResourceUpdateParams",
    "CredentialPlacement",
    "CredentialPlacementIamResourceAPIKeyPlacement",
    "CredentialPlacementIamResourcePasswordPlacement",
    "CredentialPlacementIamResourcePasswordPlacementPassword",
    "CredentialPlacementIamResourcePasswordPlacementUsername",
]


class ResourceUpdateParams(TypedDict, total=False):
    zone_id: Required[Annotated[str, PropertyInfo(alias="zoneId")]]

    application_id: Optional[str]
    """ID of the application that provides this resource (set to null to unset)"""

    application_type: Literal["native", "web"]
    """The expected type of client for this credential.

    Native clients must use localhost URLs for redirect_uris or URIs with custom
    schemes. Web clients must use https URLs and must not use localhost as the
    hostname.
    """

    credential_lifetime_seconds: Optional[int]
    """Credential lifetime override in seconds.

    Set to null to clear the override and use the default.
    """

    credential_placement: Optional[CredentialPlacement]
    """
    How the resource's API takes a vault credential that cannot go out as `Bearer`
    or `Basic`. `type` is `keycard-api-key` for an API key or `keycard-password` for
    a username and password. Token exchange reads it only when the resource's
    credential provider has type `keycard-vault`. Without it, the credential
    provider or the vault secret's type decides the token type.
    """

    credential_provider_id: Optional[str]
    """
    ID of the credential provider to associate with the resource (set to null to
    unset)
    """

    description: Optional[str]
    """Human-readable description.

    Must not contain HTML tags (e.g. `<script>`, `<div>`) or control characters.
    """

    identifier: str
    """User specified identifier, unique within the zone.

    Must not contain HTML tags (e.g. `<script>`, `<div>`) or control characters.
    """

    jwt_typ: Optional[Literal["at+jwt", "JWT"]]
    """JWT header type for credentials minted by the zone issuer.

    Null uses the default (at+jwt).
    """

    metadata: Optional[MetadataUpdateParam]
    """Entity metadata (set to null or {} to remove metadata)"""

    name: str
    """Human-readable name.

    Must not contain HTML tags (e.g. `<script>`, `<div>`) or control characters.
    """

    prefix: bool
    """
    When true, the resource identifier is treated as a URI prefix, protecting all
    URLs that share the identifier as a prefix.
    """

    scopes: Optional[SequenceNotStr[str]]
    """Scopes supported by the resource (set to null to unset)"""


_CredentialPlacementIamResourceAPIKeyPlacementReservedKeywords = TypedDict(
    "_CredentialPlacementIamResourceAPIKeyPlacementReservedKeywords",
    {
        "in": Literal["header", "query", "cookie", "scheme"],
    },
    total=False,
)


class CredentialPlacementIamResourceAPIKeyPlacement(
    _CredentialPlacementIamResourceAPIKeyPlacementReservedKeywords, total=False
):
    """How a client presents an API key.

    Token exchange returns it as `method` with the `Keycard-API-Key` token type, and leaves out `type`. A request with any other member fails with a 400.
    """

    name: Required[str]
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

    type: Required[Literal["keycard-api-key"]]
    """Token exchange issues the key as `Keycard-API-Key`."""

    scheme_parameter: str
    """
    Only with `in: scheme`: the parameter that holds the key, sent as
    `Authorization: <name> <scheme_parameter>=<key>`. An authentication parameter
    name, so an RFC 9110 `token` (§11.2).
    """


_CredentialPlacementIamResourcePasswordPlacementPasswordReservedKeywords = TypedDict(
    "_CredentialPlacementIamResourcePasswordPlacementPasswordReservedKeywords",
    {
        "in": Literal["header", "query"],
    },
    total=False,
)


class CredentialPlacementIamResourcePasswordPlacementPassword(
    _CredentialPlacementIamResourcePasswordPlacementPasswordReservedKeywords, total=False
):
    """Where a client presents one value of a username and password.

    A request with any other member fails with a 400.
    """

    name: Required[str]
    """The name of the header or query parameter, as an RFC 9110 `token` (§5.6.2).

    Header names are tokens by definition (§5.1). A query parameter name has no
    grammar of its own (RFC 3986 §3.4), so IAM holds it to the same set. Clients
    percent-encode it like any query parameter name. With `in: header`, it cannot be
    a header the client or a proxy sets itself: a forbidden request header of the
    Fetch standard, such as `Host`, `Content-Length`, `Cookie` or `Origin`, or a
    name starting `Proxy-` or `Sec-`, nor `Forwarded` or a name starting
    `X-Forwarded-`. Names match in any case.
    """


_CredentialPlacementIamResourcePasswordPlacementUsernameReservedKeywords = TypedDict(
    "_CredentialPlacementIamResourcePasswordPlacementUsernameReservedKeywords",
    {
        "in": Literal["header", "query"],
    },
    total=False,
)


class CredentialPlacementIamResourcePasswordPlacementUsername(
    _CredentialPlacementIamResourcePasswordPlacementUsernameReservedKeywords, total=False
):
    """Where a client presents one value of a username and password.

    A request with any other member fails with a 400.
    """

    name: Required[str]
    """The name of the header or query parameter, as an RFC 9110 `token` (§5.6.2).

    Header names are tokens by definition (§5.1). A query parameter name has no
    grammar of its own (RFC 3986 §3.4), so IAM holds it to the same set. Clients
    percent-encode it like any query parameter name. With `in: header`, it cannot be
    a header the client or a proxy sets itself: a forbidden request header of the
    Fetch standard, such as `Host`, `Content-Length`, `Cookie` or `Origin`, or a
    name starting `Proxy-` or `Sec-`, nor `Forwarded` or a name starting
    `X-Forwarded-`. Names match in any case.
    """


class CredentialPlacementIamResourcePasswordPlacement(TypedDict, total=False):
    """
    How a client presents each value of a username and password, such as a client ID and secret. Token exchange returns it as `method` with the `Keycard-Password` token type, and leaves out `type`. The two values must not share an `in` and a `name`, ignoring case in `name`. A request with any other member fails with a 400.
    """

    password: Required[CredentialPlacementIamResourcePasswordPlacementPassword]
    """Where a client presents one value of a username and password.

    A request with any other member fails with a 400.
    """

    type: Required[Literal["keycard-password"]]
    """Token exchange issues the username and password as `Keycard-Password`."""

    username: Required[CredentialPlacementIamResourcePasswordPlacementUsername]
    """Where a client presents one value of a username and password.

    A request with any other member fails with a 400.
    """


CredentialPlacement: TypeAlias = Union[
    CredentialPlacementIamResourceAPIKeyPlacement, CredentialPlacementIamResourcePasswordPlacement
]
