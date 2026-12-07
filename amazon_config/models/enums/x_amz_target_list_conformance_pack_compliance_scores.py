from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListConformancePackComplianceScores(str, Enum):
    STARLING_DOVE_SERVICE_LIST_CONFORMANCE_PACK_COMPLIANCE_SCORES = "StarlingDoveService.ListConformancePackComplianceScores"

    __str__ = str.__str__


XAmzTargetListConformancePackComplianceScoresOrStr: TypeAlias = Annotated[
    XAmzTargetListConformancePackComplianceScores | str,
    open_enum_validator(XAmzTargetListConformancePackComplianceScores),
]
