from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conformance_pack_compliance_scores_filters import (
    ConformancePackComplianceScoresFilters,
    ConformancePackComplianceScoresFiltersDict,
)
from .enums.sort_by import SortByOrStr
from .enums.sort_order import SortOrderOrStr


class ListConformancePackComplianceScoresRequest(SdkBaseModel):
    filters: Optional[ConformancePackComplianceScoresFilters] = Field(default=UNSET, alias="Filters")
    sort_order: Optional[SortOrderOrStr] = Field(default=UNSET, alias="SortOrder")
    """Determines the order in which conformance pack compliance scores are sorted. Either in ascending or descending
    order. By default, conformance pack compliance scores are sorted in alphabetical order by name of the conformance
    pack. Conformance pack compliance scores are sorted in reverse alphabetical order if you enter DESCENDING. You can
    sort conformance pack compliance scores by the numerical value of the compliance score by entering SCORE in the
    SortBy action. When compliance scores are sorted by SCORE, conformance packs with a compliance score of
    INSUFFICIENT_DATA will be last when sorting"""

    sort_by: Optional[SortByOrStr] = Field(default=UNSET, alias="SortBy")
    """Sorts your conformance pack compliance scores in either ascending or descending order, depending on SortOrder. By
    default, conformance pack compliance scores are sorted in alphabetical order by name of the conformance pack. Enter
    SCORE, to sort conformance pack compliance scores by the numerical value of the compliance score."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of conformance pack compliance scores returned on each page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string in a prior request that you can use to get the paginated response for the next set of
    conformance pack compliance scores."""


class ListConformancePackComplianceScoresRequestDict(TypedDict):
    filters: NotRequired[ConformancePackComplianceScoresFiltersDict]
    sort_order: NotRequired[SortOrderOrStr]
    sort_by: NotRequired[SortByOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
