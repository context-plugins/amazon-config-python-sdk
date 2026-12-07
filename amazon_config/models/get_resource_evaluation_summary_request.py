from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetResourceEvaluationSummaryRequest(SdkBaseModel):
    resource_evaluation_id: str = Field(alias="ResourceEvaluationId")
    """The unique ResourceEvaluationId of Amazon Web Services resource execution for which you want to retrieve the
    evaluation summary."""


class GetResourceEvaluationSummaryRequestDict(TypedDict):
    resource_evaluation_id: str
