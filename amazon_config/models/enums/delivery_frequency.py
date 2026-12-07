from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryFrequency(str, Enum):
    """The frequency with which Config delivers configuration snapshots."""

    ONE_HOUR = "One_Hour"
    THREE_HOURS = "Three_Hours"
    SIX_HOURS = "Six_Hours"
    TWELVE_HOURS = "Twelve_Hours"
    TWENTY_FOUR_HOURS = "TwentyFour_Hours"

    __str__ = str.__str__


DeliveryFrequencyOrStr: TypeAlias = Annotated[DeliveryFrequency | str, open_enum_validator(DeliveryFrequency)]
