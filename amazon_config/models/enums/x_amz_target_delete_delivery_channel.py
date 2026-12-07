from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDeliveryChannel(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_DELIVERY_CHANNEL = "StarlingDoveService.DeleteDeliveryChannel"

    __str__ = str.__str__


XAmzTargetDeleteDeliveryChannelOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDeliveryChannel | str, open_enum_validator(XAmzTargetDeleteDeliveryChannel)
]
