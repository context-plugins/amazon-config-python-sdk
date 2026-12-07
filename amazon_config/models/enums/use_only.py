from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UseOnly(str, Enum):
    """The recording strategy for the configuration recorder. If you set this option to ALL_SUPPORTED_RESOURCE_TYPES,
    Config records configuration changes for all supported resource types, excluding the global IAM resource types. You
    also must set the allSupported field of RecordingGroup to true. When Config adds support for a new resource type,
    Config automatically starts recording resources of that type. For a list of supported resource types, see Supported
    Resource Types in the Config developer guide. If you set this option to INCLUSION_BY_RESOURCE_TYPES, Config records
    configuration changes for o"""

    ALL_SUPPORTED_RESOURCE_TYPES = "ALL_SUPPORTED_RESOURCE_TYPES"
    INCLUSION_BY_RESOURCE_TYPES = "INCLUSION_BY_RESOURCE_TYPES"
    EXCLUSION_BY_RESOURCE_TYPES = "EXCLUSION_BY_RESOURCE_TYPES"

    __str__ = str.__str__


UseOnlyOrStr: TypeAlias = Annotated[UseOnly | str, open_enum_validator(UseOnly)]
