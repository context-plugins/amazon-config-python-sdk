from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_snapshot_delivery_properties import ConfigSnapshotDeliveryProperties, ConfigSnapshotDeliveryPropertiesDict


class DeliveryChannel(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the delivery channel. By default, Config assigns the name "default" when creating the delivery
    channel. To change the delivery channel name, you must use the DeleteDeliveryChannel action to delete your current
    delivery channel, and then you must use the PutDeliveryChannel command to create a delivery channel that has the
    desired name."""

    s3_bucket_name: Optional[str] = Field(default=UNSET, alias="s3BucketName")
    """The name of the Amazon S3 bucket to which Config delivers configuration snapshots and configuration history
    files. If you specify a bucket that belongs to another Amazon Web Services account, that bucket must have policies
    that grant access permissions to Config. For more information, see Permissions for the Amazon S3 Bucket in the
    Config Developer Guide."""

    s3_key_prefix: Optional[str] = Field(default=UNSET, alias="s3KeyPrefix")
    """The prefix for the specified Amazon S3 bucket."""

    s3_kms_key_arn: Optional[str] = Field(default=UNSET, alias="s3KmsKeyArn")
    """The Amazon Resource Name (ARN) of the Key Management Service (KMS ) KMS key (KMS key) used to encrypt objects
    delivered by Config. Must belong to the same Region as the destination S3 bucket."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="snsTopicARN")
    """The Amazon Resource Name (ARN) of the Amazon SNS topic to which Config sends notifications about configuration
    changes. If you choose a topic from another account, the topic must have policies that grant access permissions to
    Config. For more information, see Permissions for the Amazon SNS Topic in the Config Developer Guide."""

    config_snapshot_delivery_properties: Optional[ConfigSnapshotDeliveryProperties] = Field(
        default=UNSET, alias="configSnapshotDeliveryProperties"
    )


class DeliveryChannelDict(TypedDict):
    name: NotRequired[str]
    s3_bucket_name: NotRequired[str]
    s3_key_prefix: NotRequired[str]
    s3_kms_key_arn: NotRequired[str]
    sns_topic_arn: NotRequired[str]
    config_snapshot_delivery_properties: NotRequired[ConfigSnapshotDeliveryPropertiesDict]
