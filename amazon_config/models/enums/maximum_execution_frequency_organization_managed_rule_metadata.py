from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaximumExecutionFrequencyOrganizationManagedRuleMetadata(str, Enum):
    """The maximum frequency with which Config runs evaluations for a rule. This is for an Config managed rule that is
    triggered at a periodic frequency. By default, rules with a periodic trigger are evaluated every 24 hours. To change
    the frequency, specify a valid value for the MaximumExecutionFrequency parameter."""

    ONE_HOUR = "One_Hour"
    THREE_HOURS = "Three_Hours"
    SIX_HOURS = "Six_Hours"
    TWELVE_HOURS = "Twelve_Hours"
    TWENTY_FOUR_HOURS = "TwentyFour_Hours"

    __str__ = str.__str__


MaximumExecutionFrequencyOrganizationManagedRuleMetadataOrStr: TypeAlias = Annotated[
    MaximumExecutionFrequencyOrganizationManagedRuleMetadata | str,
    open_enum_validator(MaximumExecutionFrequencyOrganizationManagedRuleMetadata),
]
