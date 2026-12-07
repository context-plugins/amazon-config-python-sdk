from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrganizationConfigRuleTriggerTypeWithoutScheduledNotification(str, Enum):
    CONFIGURATION_ITEM_CHANGE_NOTIFICATION = "ConfigurationItemChangeNotification"
    OVERSIZED_CONFIGURATION_ITEM_CHANGE_NOTIFICATION = "OversizedConfigurationItemChangeNotification"

    __str__ = str.__str__


OrganizationConfigRuleTriggerTypeWithoutScheduledNotificationOrStr: TypeAlias = Annotated[
    OrganizationConfigRuleTriggerTypeWithoutScheduledNotification | str,
    open_enum_validator(OrganizationConfigRuleTriggerTypeWithoutScheduledNotification),
]
