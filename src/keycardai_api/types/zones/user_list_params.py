# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["UserListParams"]


class UserListParams(TypedDict, total=False):
    after: str
    """Cursor for forward pagination"""

    before: str
    """Cursor for backward pagination"""

    expand: List[
        Literal[
            "total_count",
            "session_count",
            "grant_count",
            "role-assignments",
            "groups",
            "credentials",
            "credentials.provider",
        ]
    ]

    filter_email: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[email]")]

    filter_external: Annotated[bool, PropertyInfo(alias="filter[external]")]
    """
    Filter by source: `false` for users managed in Keycard, `true` for users
    provisioned by an external directory. Omit to list both.
    """

    filter_groups: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[groups]")]

    filter_id: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[id]")]

    filter_identifier: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[identifier]")]

    filter_issuer: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[issuer]")]

    filter_role_scope: Annotated[Literal["unscoped", "scoped"], PropertyInfo(alias="filter[role_scope]")]
    """
    Restricts `filter[role]` and `filter[role][ne]` by grant scope: `unscoped`
    matches only unscoped (zone/org-wide) grants; `scoped` matches only scoped
    grants. Omit to match both. Requires `filter[role]` or `filter[role][ne]`.
    """

    filter_role: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[role]")]

    filter_role_ne: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[role][ne]")]

    filter_subject: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[subject]")]

    limit: int
    """Maximum number of items to return"""

    query: SequenceNotStr[str]

    query_email: Annotated[SequenceNotStr[str], PropertyInfo(alias="query[email]")]

    query_subject: Annotated[SequenceNotStr[str], PropertyInfo(alias="query[subject]")]

    role_source: Literal["user", "group", "all"]
    """
    Selects which grants `expand[]=role-assignments` returns (tagging each with
    `source`) and which grants `filter[role]` and `filter[role][ne]` match: `user`
    (direct only, the default), `group` (group-inherited only), or `all` (both
    direct and group-inherited). Requires `expand[]=role-assignments`,
    `filter[role]`, or `filter[role][ne]`.
    """

    sort: str
    """Comma-separated sort fields.

    Prefix with - for descending. Allowed: created_at, email, authenticated_at
    """
