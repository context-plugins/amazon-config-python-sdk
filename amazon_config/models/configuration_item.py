from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.configuration_item_status_configuration_item import ConfigurationItemStatusConfigurationItemOrStr
from .enums.recording_frequency import RecordingFrequencyOrStr
from .enums.resource_type_variant_ejrbeb import ResourceTypeVariantEjrbebOrStr
from .relationship import Relationship, RelationshipDict


class ConfigurationItem(SdkBaseModel):
    version: Optional[str] = UNSET
    """The version number of the resource configuration."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The 12-digit Amazon Web Services account ID associated with the resource."""

    configuration_item_capture_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="configurationItemCaptureTime"
    )
    """The time when the recording of configuration changes was initiated for the resource."""

    configuration_item_status: Optional[ConfigurationItemStatusConfigurationItemOrStr] = Field(
        default=UNSET, alias="configurationItemStatus"
    )
    """The configuration item status. Valid values include: OK – The resource configuration has been updated
    ResourceDiscovered – The resource was newly discovered ResourceNotRecorded – The resource was discovered but its
    configuration was not recorded since the recorder doesn't record resources of this type ResourceDeleted – The
    resource was deleted ResourceDeletedNotRecorded – The resource was deleted but its configuration was not recorded
    since the recorder doesn't record resources of this type"""

    configuration_state_id: Optional[str] = Field(default=UNSET, alias="configurationStateId")
    """An identifier that indicates the ordering of the configuration items of a resource."""

    configuration_item_md5_hash: Optional[str] = Field(default=UNSET, alias="configurationItemMD5Hash")
    """Unique MD5 hash that represents the configuration item's state. You can use MD5 hash to compare the states of two
    or more configuration items that are associated with the same resource."""

    arn: Optional[str] = UNSET
    """Amazon Resource Name (ARN) associated with the resource."""

    resource_type: Optional[ResourceTypeVariantEjrbebOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of Amazon Web Services resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the resource (for example, sg-xxxxxx)."""

    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The custom name of the resource, if available."""

    aws_region: Optional[str] = Field(default=UNSET, alias="awsRegion")
    """The region where the resource resides."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    """The Availability Zone associated with the resource."""

    resource_creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="resourceCreationTime")
    """The time stamp when the resource was created."""

    tags: Optional[dict[str, str]] = UNSET
    """A mapping of key value tags associated with the resource."""

    related_events: Optional[list[str]] = Field(default=UNSET, alias="relatedEvents")
    """A list of CloudTrail event IDs. A populated field indicates that the current configuration was initiated by the
    events recorded in the CloudTrail log. For more information about CloudTrail, see What Is CloudTrail. An empty field
    indicates that the current configuration was not initiated by any event. As of Version 1.3, the relatedEvents field
    is empty. You can access the LookupEvents API in the CloudTrail API Reference to retrieve the events for the
    resource."""

    relationships: Optional[list[Relationship]] = UNSET
    """A list of related Amazon Web Services resources."""

    configuration: Optional[str] = UNSET
    """A JSON-encoded string that contains the contents for the resource configuration. This string needs to be
    deserialized using json.loads() before you can access the contents."""

    supplementary_configuration: Optional[dict[str, str]] = Field(default=UNSET, alias="supplementaryConfiguration")
    """A string to string map that contains additional contents for the resource configuration.Config returns this field
    for certain resource types to supplement the information returned for the configuration field. This string to string
    map needs to be deserialized using json.loads() before you can accessing the contents."""

    recording_frequency: Optional[RecordingFrequencyOrStr] = Field(default=UNSET, alias="recordingFrequency")
    """The recording frequency that Config uses to record configuration changes for the resource. This field only
    appears in the API response when DAILY recording is enabled for a resource type. If this field is not present,
    CONTINUOUS recording is enabled for that resource type. For more information on daily recording and continuous
    recording, see Recording Frequency in the Config Developer Guide."""

    configuration_item_delivery_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="configurationItemDeliveryTime"
    )
    """The time when configuration changes for the resource were delivered. This field is optional and is not guaranteed
    to be present in a configuration item (CI). If you are using daily recording, this field will be populated. However,
    if you are using continuous recording, this field will be omitted since the delivery time is instantaneous as the CI
    is available right away. For more information on daily recording and continuous recording, see Recording Frequency
    in the Config Developer Guide."""


class ConfigurationItemDict(TypedDict):
    version: NotRequired[str]
    account_id: NotRequired[str]
    configuration_item_capture_time: NotRequired[RFC3339DateTime]
    configuration_item_status: NotRequired[ConfigurationItemStatusConfigurationItemOrStr]
    configuration_state_id: NotRequired[str]
    configuration_item_md5_hash: NotRequired[str]
    arn: NotRequired[str]
    resource_type: NotRequired[ResourceTypeVariantEjrbebOrStr]
    resource_id: NotRequired[str]
    resource_name: NotRequired[str]
    aws_region: NotRequired[str]
    availability_zone: NotRequired[str]
    resource_creation_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
    related_events: NotRequired[list[str]]
    relationships: NotRequired[list[RelationshipDict]]
    configuration: NotRequired[str]
    supplementary_configuration: NotRequired[dict[str, str]]
    recording_frequency: NotRequired[RecordingFrequencyOrStr]
    configuration_item_delivery_time: NotRequired[RFC3339DateTime]
