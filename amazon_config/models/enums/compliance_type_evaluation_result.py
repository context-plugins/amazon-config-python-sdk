from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceTypeEvaluationResult(str, Enum):
    """Indicates whether the Amazon Web Services resource complies with the Config rule that evaluated it. For the
    EvaluationResult data type, Config supports only the COMPLIANT, NON_COMPLIANT, and NOT_APPLICABLE values. Config
    does not support the INSUFFICIENT_DATA value for the EvaluationResult data type."""

    COMPLIANT = "COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


ComplianceTypeEvaluationResultOrStr: TypeAlias = Annotated[
    ComplianceTypeEvaluationResult | str, open_enum_validator(ComplianceTypeEvaluationResult)
]
