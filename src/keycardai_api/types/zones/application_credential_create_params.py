# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, TypeAlias, TypedDict

__all__ = [
    "ApplicationCredentialCreateParams",
    "IamApplicationCredentialCreateToken",
    "IamApplicationCredentialCreatePassword",
    "IamApplicationCredentialCreatePublicKey",
    "IamApplicationCredentialCreateURL",
    "IamApplicationCredentialCreatePublic",
]


class IamApplicationCredentialCreateToken(TypedDict, total=False):
    application_id: Required[str]
    """ID of the application this credential belongs to"""

    provider_id: Required[str]
    """ID of the provider issuing tokens this credential verifies"""

    type: Required[Literal["token"]]

    allowed_audience: str
    """Version 2 only.

    Audience the token's `aud` must contain. When omitted, the zone's issuer URL is
    required.
    """

    authentication_condition: str
    """Version 2 only.

    CEL predicate over the token's `claims` that must evaluate to true.
    """

    subject: str
    """Subject identifier for the token.

    When omitted, any token from the provider is accepted without checking
    application-specific claims. A version 2 credential must set subject or
    authentication_condition.
    """

    version: Literal[1, 2]
    """Credential behavior version.

    Immutable. Version 1 is deprecated, as is omitting this field, which defaults to
    version 1. Explicitly set version to 2 for new credentials. A version 2
    credential's identifier is its ID, which the workload sends as client_id.
    """


class IamApplicationCredentialCreatePassword(TypedDict, total=False):
    application_id: Required[str]
    """ID of the application this credential belongs to"""

    type: Required[Literal["password"]]

    identifier: str
    """
    Username for password credential, also used as OAuth 2.0 client ID
    (auto-generated if not provided)
    """


class IamApplicationCredentialCreatePublicKey(TypedDict, total=False):
    application_id: Required[str]
    """ID of the application this credential belongs to"""

    jwks_uri: Required[str]
    """JWKS URI to retrieve public keys from"""

    type: Required[Literal["public-key"]]

    identifier: str
    """
    Client ID for public key credential, also used as OAuth 2.0 client ID
    (auto-generated if not provided)
    """


class IamApplicationCredentialCreateURL(TypedDict, total=False):
    application_id: Required[str]
    """ID of the application this credential belongs to"""

    identifier: Required[str]
    """URL of the credential (must be a valid URL)"""

    type: Required[Literal["url"]]


class IamApplicationCredentialCreatePublic(TypedDict, total=False):
    application_id: Required[str]
    """ID of the application this credential belongs to"""

    type: Required[Literal["public"]]

    identifier: str
    """
    Identifier for public credential, also used as OAuth 2.0 client ID
    (auto-generated if not provided)
    """


ApplicationCredentialCreateParams: TypeAlias = Union[
    IamApplicationCredentialCreateToken,
    IamApplicationCredentialCreatePassword,
    IamApplicationCredentialCreatePublicKey,
    IamApplicationCredentialCreateURL,
    IamApplicationCredentialCreatePublic,
]
