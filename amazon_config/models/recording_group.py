from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_variant_rnfxzq import ResourceTypeVariantRnfxzqOrStr
from .exclusion_by_resource_types import ExclusionByResourceTypes, ExclusionByResourceTypesDict
from .recording_strategy import RecordingStrategy, RecordingStrategyDict


class RecordingGroup(SdkBaseModel):
    all_supported: Optional[bool] = Field(default=UNSET, alias="allSupported")
    """Specifies whether Config records configuration changes for all supported resource types, excluding the global IAM
    resource types. If you set this field to true, when Config adds support for a new resource type, Config starts
    recording resources of that type automatically. If you set this field to true, you cannot enumerate specific
    resource types to record in the resourceTypes field of RecordingGroup, or to exclude in the resourceTypes field of
    ExclusionByResourceTypes. Region availability Check Resource Coverage by Region Availability to see if a resource
    type is supported in the Amazon Web S"""

    include_global_resource_types: Optional[bool] = Field(default=UNSET, alias="includeGlobalResourceTypes")
    """This option is a bundle which only applies to the global IAM resource types: IAM users, groups, roles, and
    customer managed policies. These global IAM resource types can only be recorded by Config in Regions where Config
    was available before February 2022. You cannot be record the global IAM resouce types in Regions supported by Config
    after February 2022. For a list of those Regions, see Recording Amazon Web Services Resources | Global Resources.
    Aurora global clusters are recorded in all enabled Regions The AWS::RDS::GlobalCluster resource type will be
    recorded in all supported Config Region"""

    resource_types: Optional[list[ResourceTypeVariantRnfxzqOrStr]] = Field(default=UNSET, alias="resourceTypes")
    """A comma-separated list that specifies which resource types Config records. For a list of valid resourceTypes
    values, see the Resource Type Value column in Supported Amazon Web Services resource Types in the Config developer
    guide. Required and optional fields Optionally, you can set the useOnly field of RecordingStrategy to
    INCLUSION_BY_RESOURCE_TYPES. To record all configuration changes, set the allSupported field of RecordingGroup to
    true, and either omit this field or don't specify any resource types in this field. If you set the allSupported
    field to false and specify values for resourceTy"""

    exclusion_by_resource_types: Optional[ExclusionByResourceTypes] = Field(
        default=UNSET, alias="exclusionByResourceTypes"
    )
    recording_strategy: Optional[RecordingStrategy] = Field(default=UNSET, alias="recordingStrategy")


class RecordingGroupDict(TypedDict):
    all_supported: NotRequired[bool]
    include_global_resource_types: NotRequired[bool]
    resource_types: NotRequired[list[ResourceTypeVariantRnfxzqOrStr]]
    exclusion_by_resource_types: NotRequired[ExclusionByResourceTypesDict]
    recording_strategy: NotRequired[RecordingStrategyDict]
