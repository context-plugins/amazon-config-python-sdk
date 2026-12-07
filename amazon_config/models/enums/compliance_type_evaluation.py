from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceTypeEvaluation(str, Enum):
    """Indicates whether the Amazon Web Services resource complies with the Config rule that it was evaluated against.
    For the Evaluation data type, Config supports only the COMPLIANT, NON_COMPLIANT, and NOT_APPLICABLE values. Config
    does not support the INSUFFICIENT_DATA value for this data type. Similarly, Config does not accept INSUFFICIENT_DATA
    as the value for ComplianceType from a PutEvaluations request. For example, an Lambda function for a custom Config
    rule cannot pass an INSUFFICIENT_DATA value to Config."""

    COMPLIANT = "COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


ComplianceTypeEvaluationOrStr: TypeAlias = Annotated[
    ComplianceTypeEvaluation | str, open_enum_validator(ComplianceTypeEvaluation)
]
