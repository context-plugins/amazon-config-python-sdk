from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceTypeConfigRuleComplianceFilters(str, Enum):
    """The rule compliance status. For the ConfigRuleComplianceFilters data type, Config supports only COMPLIANT and
    NON_COMPLIANT. Config does not support the NOT_APPLICABLE and the INSUFFICIENT_DATA values."""

    COMPLIANT = "COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


ComplianceTypeConfigRuleComplianceFiltersOrStr: TypeAlias = Annotated[
    ComplianceTypeConfigRuleComplianceFilters | str, open_enum_validator(ComplianceTypeConfigRuleComplianceFilters)
]
