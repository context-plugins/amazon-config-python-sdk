from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaximumExecutionFrequency(str, Enum):
    """The frequency at which you want Config to run evaluations for a custom rule with a periodic trigger. If you
    specify a value for MaximumExecutionFrequency, then MessageType must use the ScheduledNotification value. By
    default, rules with a periodic trigger are evaluated every 24 hours. To change the frequency, specify a valid value
    for the MaximumExecutionFrequency parameter. Based on the valid value you choose, Config runs evaluations once for
    each valid value. For example, if you choose Three_Hours, Config runs evaluations once every three hours. In this
    case, Three_Hours is the frequency of"""

    ONE_HOUR = "One_Hour"
    THREE_HOURS = "Three_Hours"
    SIX_HOURS = "Six_Hours"
    TWELVE_HOURS = "Twelve_Hours"
    TWENTY_FOUR_HOURS = "TwentyFour_Hours"

    __str__ = str.__str__


MaximumExecutionFrequencyOrStr: TypeAlias = Annotated[
    MaximumExecutionFrequency | str, open_enum_validator(MaximumExecutionFrequency)
]
