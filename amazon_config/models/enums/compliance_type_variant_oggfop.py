from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComplianceTypeVariantOggfop(str, Enum):
    """Filters the results by compliance. The allowed values are COMPLIANT and NON_COMPLIANT. INSUFFICIENT_DATA is not
    supported."""

    COMPLIANT = "COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"
    INSUFFICIENT_DATA = "INSUFFICIENT_DATA"

    __str__ = str.__str__


ComplianceTypeVariantOggfopOrStr: TypeAlias = Annotated[
    ComplianceTypeVariantOggfop | str, open_enum_validator(ComplianceTypeVariantOggfop)
]
