from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsConfigConnectorApi(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_CONNECTOR = "StarlingDoveService.DeleteConnector"

    __str__ = str.__str__


XAmzTargetAwsConfigConnectorApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsConfigConnectorApi | str, open_enum_validator(XAmzTargetAwsConfigConnectorApi)
]
