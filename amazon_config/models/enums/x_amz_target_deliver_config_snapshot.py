from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeliverConfigSnapshot(str, Enum):
    STARLING_DOVE_SERVICE_DELIVER_CONFIG_SNAPSHOT = "StarlingDoveService.DeliverConfigSnapshot"

    __str__ = str.__str__


XAmzTargetDeliverConfigSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetDeliverConfigSnapshot | str, open_enum_validator(XAmzTargetDeliverConfigSnapshot)
]
