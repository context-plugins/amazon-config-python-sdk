from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDeliveryChannels(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_DELIVERY_CHANNELS = "StarlingDoveService.DescribeDeliveryChannels"

    __str__ = str.__str__


XAmzTargetDescribeDeliveryChannelsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDeliveryChannels | str, open_enum_validator(XAmzTargetDescribeDeliveryChannels)
]
