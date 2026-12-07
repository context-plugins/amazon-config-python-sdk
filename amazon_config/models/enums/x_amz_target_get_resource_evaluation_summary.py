from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetResourceEvaluationSummary(str, Enum):
    STARLING_DOVE_SERVICE_GET_RESOURCE_EVALUATION_SUMMARY = "StarlingDoveService.GetResourceEvaluationSummary"

    __str__ = str.__str__


XAmzTargetGetResourceEvaluationSummaryOrStr: TypeAlias = Annotated[
    XAmzTargetGetResourceEvaluationSummary | str, open_enum_validator(XAmzTargetGetResourceEvaluationSummary)
]
