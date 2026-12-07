from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceTypeWithoutNotapplicable(str, Enum):
    """The compliance status of the conformance pack."""

    COMPLIANT = "COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


ComplianceTypeWithoutNotapplicableOrStr: TypeAlias = Annotated[
    ComplianceTypeWithoutNotapplicable | str, open_enum_validator(ComplianceTypeWithoutNotapplicable)
]
