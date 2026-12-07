from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateResourceTypes(str, Enum):
    STARLING_DOVE_SERVICE_DISASSOCIATE_RESOURCE_TYPES = "StarlingDoveService.DisassociateResourceTypes"

    __str__ = str.__str__


XAmzTargetDisassociateResourceTypesOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateResourceTypes | str, open_enum_validator(XAmzTargetDisassociateResourceTypes)
]
