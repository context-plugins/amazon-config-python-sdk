from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceGetResourceEvaluationSummaryResponse(str, Enum):
    """The compliance status of the resource evaluation summary."""

    COMPLIANT = "COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


ComplianceGetResourceEvaluationSummaryResponseOrStr: TypeAlias = Annotated[
    ComplianceGetResourceEvaluationSummaryResponse | str,
    open_enum_validator(ComplianceGetResourceEvaluationSummaryResponse),
]
