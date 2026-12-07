from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociateResourceTypes(str, Enum):
    STARLING_DOVE_SERVICE_ASSOCIATE_RESOURCE_TYPES = "StarlingDoveService.AssociateResourceTypes"

    __str__ = str.__str__


XAmzTargetAssociateResourceTypesOrStr: TypeAlias = Annotated[
    XAmzTargetAssociateResourceTypes | str, open_enum_validator(XAmzTargetAssociateResourceTypes)
]
