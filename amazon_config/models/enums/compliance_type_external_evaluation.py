from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceTypeExternalEvaluation(str, Enum):
    """The compliance of the Amazon Web Services resource. The valid values are COMPLIANT, NON_COMPLIANT, and
    NOT_APPLICABLE."""

    COMPLIANT = "COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


ComplianceTypeExternalEvaluationOrStr: TypeAlias = Annotated[
    ComplianceTypeExternalEvaluation | str, open_enum_validator(ComplianceTypeExternalEvaluation)
]
