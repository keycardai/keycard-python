# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["RoleListParams"]


class RoleListParams(TypedDict, total=False):
    zone_id: Required[Annotated[str, PropertyInfo(alias="zoneId")]]

    after: str

    before: str

    expand: List[Literal["total_count"]]

    filter_scope_id: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[scope_id]")]

    filter_scoped: Annotated[bool, PropertyInfo(alias="filter[scoped]")]

    limit: int
