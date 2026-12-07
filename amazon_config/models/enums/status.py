from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """Indicates deployment status of an organization conformance pack. When management account calls
    PutOrganizationConformancePack for the first time, conformance pack status is created in all the member accounts.
    When management account calls PutOrganizationConformancePack for the second time, conformance pack status is updated
    in all the member accounts. Additionally, conformance pack status is updated when one or more member accounts join
    or leave an organization. Conformance pack status is deleted when the management account deletes
    OrganizationConformancePack in all the member accounts and dis"""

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


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
