from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutDeliveryChannel(str, Enum):
    STARLING_DOVE_SERVICE_PUT_DELIVERY_CHANNEL = "StarlingDoveService.PutDeliveryChannel"

    __str__ = str.__str__


XAmzTargetPutDeliveryChannelOrStr: TypeAlias = Annotated[
    XAmzTargetPutDeliveryChannel | str, open_enum_validator(XAmzTargetPutDeliveryChannel)
]
