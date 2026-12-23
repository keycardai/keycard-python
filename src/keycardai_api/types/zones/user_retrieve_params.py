# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["UserRetrieveParams"]


class UserRetrieveParams(TypedDict, total=False):
    zone_id: Required[Annotated[str, PropertyInfo(alias="zoneId")]]

    expand: List[Literal["role-assignments", "groups", "credentials", "credentials.provider"]]

    role_source: Literal["user", "group", "all"]
