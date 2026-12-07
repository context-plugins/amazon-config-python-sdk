from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrganizationConfigRuleTriggerType(str, Enum):
    CONFIGURATION_ITEM_CHANGE_NOTIFICATION = "ConfigurationItemChangeNotification"
    OVERSIZED_CONFIGURATION_ITEM_CHANGE_NOTIFICATION = "OversizedConfigurationItemChangeNotification"
    SCHEDULED_NOTIFICATION = "ScheduledNotification"

    __str__ = str.__str__


OrganizationConfigRuleTriggerTypeOrStr: TypeAlias = Annotated[
    OrganizationConfigRuleTriggerType | str, open_enum_validator(OrganizationConfigRuleTriggerType)
]
