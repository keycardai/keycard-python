# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["RoleListResponse", "Item", "Pagination"]


class Item(BaseModel):
    id: str

    created_at: datetime

    principal_id: str

    principal_type: str

    role_id: str

    role_identifier: str
    """
    Role identifier: a lowercase slug (letters and digits separated by single
    hyphens or underscores), unique per owner type within a zone. Role identifiers
    surface in policy evaluation, so the slug restriction keeps them unambiguous in
    policy text.
    """

    role_owner_type: Literal["platform", "customer"]

    updated_at: datetime

    zone_id: str

    scope_id: Optional[str] = None

    scope_type: Optional[str] = None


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


class RoleListResponse(BaseModel):
    items: List[Item]

    pagination: Pagination
    """Cursor-based pagination metadata returned alongside a list of results"""
