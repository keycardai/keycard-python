# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["RoleAssignResponse"]


class RoleAssignResponse(BaseModel):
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
