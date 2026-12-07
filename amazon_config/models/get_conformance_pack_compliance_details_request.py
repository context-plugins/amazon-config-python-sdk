from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conformance_pack_evaluation_filters import ConformancePackEvaluationFilters, ConformancePackEvaluationFiltersDict


class GetConformancePackComplianceDetailsRequest(SdkBaseModel):
    conformance_pack_name: str = Field(alias="ConformancePackName")
    """Name of the conformance pack."""

    filters: Optional[ConformancePackEvaluationFilters] = Field(default=UNSET, alias="Filters")
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of evaluation results returned on each page. If you do no specify a number, Config uses the
    default. The default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned in a previous request that you use to request the next page of results in a
    paginated response."""


class GetConformancePackComplianceDetailsRequestDict(TypedDict):
    conformance_pack_name: str
    filters: NotRequired[ConformancePackEvaluationFiltersDict]
    limit: NotRequired[int]
    next_token: NotRequired[str]
