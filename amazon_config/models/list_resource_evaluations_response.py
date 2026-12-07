from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_evaluation import ResourceEvaluation, ResourceEvaluationDict


class ListResourceEvaluationsResponse(SdkBaseModel):
    resource_evaluations: Optional[list[ResourceEvaluation]] = Field(default=UNSET, alias="ResourceEvaluations")
    """Returns a ResourceEvaluations object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class ListResourceEvaluationsResponseDict(TypedDict):
    resource_evaluations: NotRequired[list[ResourceEvaluationDict]]
    next_token: NotRequired[str]
