from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListResourceEvaluations(str, Enum):
    STARLING_DOVE_SERVICE_LIST_RESOURCE_EVALUATIONS = "StarlingDoveService.ListResourceEvaluations"

    __str__ = str.__str__


XAmzTargetListResourceEvaluationsOrStr: TypeAlias = Annotated[
    XAmzTargetListResourceEvaluations | str, open_enum_validator(XAmzTargetListResourceEvaluations)
]
