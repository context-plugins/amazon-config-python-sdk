from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceTypeConformancePackRuleCompliance(str, Enum):
    """Compliance of the Config rule."""

    COMPLIANT = "COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


ComplianceTypeConformancePackRuleComplianceOrStr: TypeAlias = Annotated[
    ComplianceTypeConformancePackRuleCompliance | str, open_enum_validator(ComplianceTypeConformancePackRuleCompliance)
]
