from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigurationItemStatusConfigurationItem(str, Enum):
    """The configuration item status. Valid values include: OK – The resource configuration has been updated
    ResourceDiscovered – The resource was newly discovered ResourceNotRecorded – The resource was discovered but its
    configuration was not recorded since the recorder doesn't record resources of this type ResourceDeleted – The
    resource was deleted ResourceDeletedNotRecorded – The resource was deleted but its configuration was not recorded
    since the recorder doesn't record resources of this type"""

    OK = "OK"
    RESOURCE_DISCOVERED = "ResourceDiscovered"
    RESOURCE_NOT_RECORDED = "ResourceNotRecorded"
    RESOURCE_DELETED = "ResourceDeleted"
    RESOURCE_DELETED_NOT_RECORDED = "ResourceDeletedNotRecorded"

    __str__ = str.__str__


ConfigurationItemStatusConfigurationItemOrStr: TypeAlias = Annotated[
    ConfigurationItemStatusConfigurationItem | str, open_enum_validator(ConfigurationItemStatusConfigurationItem)
]
