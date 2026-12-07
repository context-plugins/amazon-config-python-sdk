from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDeliveryChannelStatus(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_DELIVERY_CHANNEL_STATUS = "StarlingDoveService.DescribeDeliveryChannelStatus"

    __str__ = str.__str__


XAmzTargetDescribeDeliveryChannelStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDeliveryChannelStatus | str, open_enum_validator(XAmzTargetDescribeDeliveryChannelStatus)
]
