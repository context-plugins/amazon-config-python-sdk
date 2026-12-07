from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_evaluation_filters import ResourceEvaluationFilters, ResourceEvaluationFiltersDict


class ListResourceEvaluationsRequest(SdkBaseModel):
    filters: Optional[ResourceEvaluationFilters] = Field(default=UNSET, alias="Filters")
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of evaluations returned on each page. The default is 10. You cannot specify a number greater
    than 100. If you specify 0, Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class ListResourceEvaluationsRequestDict(TypedDict):
    filters: NotRequired[ResourceEvaluationFiltersDict]
    limit: NotRequired[int]
    next_token: NotRequired[str]
