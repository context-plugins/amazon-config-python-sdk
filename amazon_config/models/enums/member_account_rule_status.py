from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MemberAccountRuleStatus(str, Enum):
    """Indicates deployment status for Config rule in the member account. When management account calls
    PutOrganizationConfigRule action for the first time, Config rule status is created in the member account. When
    management account calls PutOrganizationConfigRule action for the second time, Config rule status is updated in the
    member account. Config rule status is deleted when the management account deletes OrganizationConfigRule and
    disables service access for config-multiaccountsetup.amazonaws.com. Config sets the state of the rule to:
    CREATE_SUCCESSFUL when Config rule has been created in the me"""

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


MemberAccountRuleStatusOrStr: TypeAlias = Annotated[
    MemberAccountRuleStatus | str, open_enum_validator(MemberAccountRuleStatus)
]
