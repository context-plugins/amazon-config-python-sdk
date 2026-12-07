from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationContext(SdkBaseModel):
    evaluation_context_identifier: Optional[str] = Field(default=UNSET, alias="EvaluationContextIdentifier")
    """A unique EvaluationContextIdentifier ID for an EvaluationContext."""


class EvaluationContextDict(TypedDict):
    evaluation_context_identifier: NotRequired[str]
