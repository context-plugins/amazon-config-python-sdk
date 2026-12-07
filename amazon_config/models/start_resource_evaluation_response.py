from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartResourceEvaluationResponse(SdkBaseModel):
    resource_evaluation_id: Optional[str] = Field(default=UNSET, alias="ResourceEvaluationId")
    """A unique ResourceEvaluationId that is associated with a single execution."""


class StartResourceEvaluationResponseDict(TypedDict):
    resource_evaluation_id: NotRequired[str]
