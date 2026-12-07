from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaximumExecutionFrequencyVariantLqarmd(str, Enum):
    """The maximum frequency with which Config runs evaluations for a rule. Your Config Custom Policy rule is triggered
    when Config delivers the configuration snapshot. For more information, see ConfigSnapshotDeliveryProperties."""

    ONE_HOUR = "One_Hour"
    THREE_HOURS = "Three_Hours"
    SIX_HOURS = "Six_Hours"
    TWELVE_HOURS = "Twelve_Hours"
    TWENTY_FOUR_HOURS = "TwentyFour_Hours"

    __str__ = str.__str__


MaximumExecutionFrequencyVariantLqarmdOrStr: TypeAlias = Annotated[
    MaximumExecutionFrequencyVariantLqarmd | str, open_enum_validator(MaximumExecutionFrequencyVariantLqarmd)
]
