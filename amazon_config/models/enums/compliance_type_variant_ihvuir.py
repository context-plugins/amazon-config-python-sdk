from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceTypeVariantIhvuir(str, Enum):
    COMPLIANT = "COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


ComplianceTypeVariantIhvuirOrStr: TypeAlias = Annotated[
    ComplianceTypeVariantIhvuir | str, open_enum_validator(ComplianceTypeVariantIhvuir)
]
