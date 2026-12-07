from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetComplianceDetailsByResource(str, Enum):
    STARLING_DOVE_SERVICE_GET_COMPLIANCE_DETAILS_BY_RESOURCE = "StarlingDoveService.GetComplianceDetailsByResource"

    __str__ = str.__str__


XAmzTargetGetComplianceDetailsByResourceOrStr: TypeAlias = Annotated[
    XAmzTargetGetComplianceDetailsByResource | str, open_enum_validator(XAmzTargetGetComplianceDetailsByResource)
]
