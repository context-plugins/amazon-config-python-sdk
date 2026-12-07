from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_authorization import AggregationAuthorization, AggregationAuthorizationDict


class PutAggregationAuthorizationResponse(SdkBaseModel):
    aggregation_authorization: Optional[AggregationAuthorization] = Field(
        default=UNSET, alias="AggregationAuthorization"
    )


class PutAggregationAuthorizationResponseDict(TypedDict):
    aggregation_authorization: NotRequired[AggregationAuthorizationDict]
