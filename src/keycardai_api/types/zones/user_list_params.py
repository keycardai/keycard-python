# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["UserListParams"]


class UserListParams(TypedDict, total=False):
    after: str

    before: str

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

    filter_groups: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[groups]")]

    filter_id: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[id]")]

    filter_identifier: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[identifier]")]

    filter_issuer: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[issuer]")]

    filter_role_scope: Annotated[Literal["unscoped", "scoped"], PropertyInfo(alias="filter[role_scope]")]

    filter_role: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[role]")]

    filter_role_ne: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[role][ne]")]

    filter_subject: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[subject]")]

    limit: int

    query: SequenceNotStr[str]

    query_email: Annotated[SequenceNotStr[str], PropertyInfo(alias="query[email]")]

    query_subject: Annotated[SequenceNotStr[str], PropertyInfo(alias="query[subject]")]

    role_source: Literal["user", "group", "all"]

    sort: str
