from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.evaluation_mode_resource_evaluation_filters import EvaluationModeResourceEvaluationFiltersOrStr
from .time_window import TimeWindow, TimeWindowDict


class ResourceEvaluationFilters(SdkBaseModel):
    evaluation_mode: Optional[EvaluationModeResourceEvaluationFiltersOrStr] = Field(
        default=UNSET, alias="EvaluationMode"
    )
    """Filters all resource evaluations results based on an evaluation mode. Currently, DECTECTIVE is not supported as a
    valid value. Ignore other documentation stating otherwise."""

    time_window: Optional[TimeWindow] = Field(default=UNSET, alias="TimeWindow")
    evaluation_context_identifier: Optional[str] = Field(default=UNSET, alias="EvaluationContextIdentifier")
    """Filters evaluations for a given infrastructure deployment. For example: CFN Stack."""


class ResourceEvaluationFiltersDict(TypedDict):
    evaluation_mode: NotRequired[EvaluationModeResourceEvaluationFiltersOrStr]
    time_window: NotRequired[TimeWindowDict]
    evaluation_context_identifier: NotRequired[str]
