from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrganizationRuleStatus(str, Enum):
    """Indicates deployment status of an organization Config rule. When management account calls
    PutOrganizationConfigRule action for the first time, Config rule status is created in all the member accounts. When
    management account calls PutOrganizationConfigRule action for the second time, Config rule status is updated in all
    the member accounts. Additionally, Config rule status is updated when one or more member accounts join or leave an
    organization. Config rule status is deleted when the management account deletes OrganizationConfigRule in all the
    member accounts and disables service access for c"""

    CREATE_SUCCESSFUL = "CREATE_SUCCESSFUL"
    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    CREATE_FAILED = "CREATE_FAILED"
    DELETE_SUCCESSFUL = "DELETE_SUCCESSFUL"
    DELETE_FAILED = "DELETE_FAILED"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    UPDATE_SUCCESSFUL = "UPDATE_SUCCESSFUL"
    UPDATE_IN_PROGRESS = "UPDATE_IN_PROGRESS"
    UPDATE_FAILED = "UPDATE_FAILED"

    __str__ = str.__str__


OrganizationRuleStatusOrStr: TypeAlias = Annotated[
    OrganizationRuleStatus | str, open_enum_validator(OrganizationRuleStatus)
]
