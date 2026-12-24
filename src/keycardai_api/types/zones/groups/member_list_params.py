# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["MemberListParams"]


class MemberListParams(TypedDict, total=False):
    zone_id: Required[Annotated[str, PropertyInfo(alias="zoneId")]]

    after: str
    """Cursor for forward pagination"""

    before: str
    """Cursor for backward pagination"""

    expand: List[Literal["total_count", "user"]]

    filter_id: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[id]")]
    """Filter by up to 100 user IDs, without cursors."""

    limit: int
    """Maximum number of items to return"""

    query: SequenceNotStr[str]
    """Search members by their user's email or `subject` (substring match)"""
