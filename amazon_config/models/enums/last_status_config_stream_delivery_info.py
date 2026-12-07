from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastStatusConfigStreamDeliveryInfo(str, Enum):
    """Status of the last attempted delivery. Note Providing an SNS topic on a DeliveryChannel for Config is optional.
    If the SNS delivery is turned off, the last status will be Not_Applicable."""

    SUCCESS = "Success"
    FAILURE = "Failure"
    NOT_APPLICABLE = "Not_Applicable"

    __str__ = str.__str__


LastStatusConfigStreamDeliveryInfoOrStr: TypeAlias = Annotated[
    LastStatusConfigStreamDeliveryInfo | str, open_enum_validator(LastStatusConfigStreamDeliveryInfo)
]
