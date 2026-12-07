from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceTypeGetAggregateComplianceDetailsByConfigRuleRequest(str, Enum):
    """The resource compliance status. For the GetAggregateComplianceDetailsByConfigRuleRequest data type, Config
    supports only the COMPLIANT and NON_COMPLIANT. Config does not support the NOT_APPLICABLE and INSUFFICIENT_DATA
    values."""

    COMPLIANT = "COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


ComplianceTypeGetAggregateComplianceDetailsByConfigRuleRequestOrStr: TypeAlias = Annotated[
    ComplianceTypeGetAggregateComplianceDetailsByConfigRuleRequest | str,
    open_enum_validator(ComplianceTypeGetAggregateComplianceDetailsByConfigRuleRequest),
]
