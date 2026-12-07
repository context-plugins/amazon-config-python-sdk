from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.configuration_item_status import ConfigurationItemStatusOrStr
from .enums.recording_frequency import RecordingFrequencyOrStr
from .enums.resource_type_variant_ejrbeb import ResourceTypeVariantEjrbebOrStr


class BaseConfigurationItem(SdkBaseModel):
    version: Optional[str] = UNSET
    """The version number of the resource configuration."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The 12-digit Amazon Web Services account ID associated with the resource."""

    configuration_item_capture_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="configurationItemCaptureTime"
    )
    """The time when the recording of configuration changes was initiated for the resource."""

    configuration_item_status: Optional[ConfigurationItemStatusOrStr] = Field(
        default=UNSET, alias="configurationItemStatus"
    )
    """The configuration item status. Valid values include: OK – The resource configuration has been updated.
    ResourceDiscovered – The resource was newly discovered. ResourceNotRecorded – The resource was discovered, but its
    configuration was not recorded since the recorder doesn't record resources of this type. ResourceDeleted – The
    resource was deleted ResourceDeletedNotRecorded – The resource was deleted, but its configuration was not recorded
    since the recorder doesn't record resources of this type."""

    configuration_state_id: Optional[str] = Field(default=UNSET, alias="configurationStateId")
    """An identifier that indicates the ordering of the configuration items of a resource."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the resource."""

    resource_type: Optional[ResourceTypeVariantEjrbebOrStr] = Field(default=UNSET, alias="resourceType")
    """The type of Amazon Web Services resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the resource (for example., sg-xxxxxx)."""

    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The custom name of the resource, if available."""

    aws_region: Optional[str] = Field(default=UNSET, alias="awsRegion")
    """The region where the resource resides."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    """The Availability Zone associated with the resource."""

    resource_creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="resourceCreationTime")
    """The time stamp when the resource was created."""

    configuration: Optional[str] = UNSET
    """A JSON-encoded string that contains the contents for the resource configuration. This string needs to be
    deserialized using json.loads() before you can access the contents."""

    supplementary_configuration: Optional[dict[str, str]] = Field(default=UNSET, alias="supplementaryConfiguration")
    """A string to string map that contains additional contents for the resource configuration.Config returns this field
    for certain resource types to supplement the information returned for the configuration field. This string needs to
    be deserialized using json.loads() before you can access the contents."""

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


class BaseConfigurationItemDict(TypedDict):
    version: NotRequired[str]
    account_id: NotRequired[str]
    configuration_item_capture_time: NotRequired[RFC3339DateTime]
    configuration_item_status: NotRequired[ConfigurationItemStatusOrStr]
    configuration_state_id: NotRequired[str]
    arn: NotRequired[str]
    resource_type: NotRequired[ResourceTypeVariantEjrbebOrStr]
    resource_id: NotRequired[str]
    resource_name: NotRequired[str]
    aws_region: NotRequired[str]
    availability_zone: NotRequired[str]
    resource_creation_time: NotRequired[RFC3339DateTime]
    configuration: NotRequired[str]
    supplementary_configuration: NotRequired[dict[str, str]]
    recording_frequency: NotRequired[RecordingFrequencyOrStr]
    configuration_item_delivery_time: NotRequired[RFC3339DateTime]
