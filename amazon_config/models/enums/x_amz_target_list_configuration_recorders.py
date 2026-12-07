from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListConfigurationRecorders(str, Enum):
    STARLING_DOVE_SERVICE_LIST_CONFIGURATION_RECORDERS = "StarlingDoveService.ListConfigurationRecorders"

    __str__ = str.__str__


XAmzTargetListConfigurationRecordersOrStr: TypeAlias = Annotated[
    XAmzTargetListConfigurationRecorders | str, open_enum_validator(XAmzTargetListConfigurationRecorders)
]
