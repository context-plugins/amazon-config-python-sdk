from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantXlhgkz(str, Enum):
    """Indicates deployment status for conformance pack in a member account. When management account calls
    PutOrganizationConformancePack action for the first time, conformance pack status is created in the member account.
    When management account calls PutOrganizationConformancePack action for the second time, conformance pack status is
    updated in the member account. Conformance pack status is deleted when the management account deletes
    OrganizationConformancePack and disables service access for config-multiaccountsetup.amazonaws.com. Config sets the
    state of the conformance pack to: CREATE_SUCCESSFU"""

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


StatusVariantXlhgkzOrStr: TypeAlias = Annotated[StatusVariantXlhgkz | str, open_enum_validator(StatusVariantXlhgkz)]
