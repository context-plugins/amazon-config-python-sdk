from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageType(str, Enum):
    """The type of notification that triggers Config to run an evaluation for a rule. You can specify the following
    notification types: ConfigurationItemChangeNotification - Triggers an evaluation when Config delivers a
    configuration item as a result of a resource change. OversizedConfigurationItemChangeNotification - Triggers an
    evaluation when Config delivers an oversized configuration item. Config may generate this notification type when a
    resource changes and the notification exceeds the maximum size allowed by Amazon SNS. ScheduledNotification -
    Triggers a periodic evaluation at the frequency sp"""

    CONFIGURATION_ITEM_CHANGE_NOTIFICATION = "ConfigurationItemChangeNotification"
    CONFIGURATION_SNAPSHOT_DELIVERY_COMPLETED = "ConfigurationSnapshotDeliveryCompleted"
    SCHEDULED_NOTIFICATION = "ScheduledNotification"
    OVERSIZED_CONFIGURATION_ITEM_CHANGE_NOTIFICATION = "OversizedConfigurationItemChangeNotification"

    __str__ = str.__str__


MessageTypeOrStr: TypeAlias = Annotated[MessageType | str, open_enum_validator(MessageType)]
