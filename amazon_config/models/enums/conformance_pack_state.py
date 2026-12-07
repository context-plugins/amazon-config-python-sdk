from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConformancePackState(str, Enum):
    """Indicates deployment status of conformance pack. Config sets the state of the conformance pack to:
    CREATE_IN_PROGRESS when a conformance pack creation is in progress for an account. CREATE_COMPLETE when a
    conformance pack has been successfully created in your account. CREATE_FAILED when a conformance pack creation
    failed in your account. DELETE_IN_PROGRESS when a conformance pack deletion is in progress. DELETE_FAILED when a
    conformance pack deletion failed in your account."""

    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    CREATE_COMPLETE = "CREATE_COMPLETE"
    CREATE_FAILED = "CREATE_FAILED"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


ConformancePackStateOrStr: TypeAlias = Annotated[ConformancePackState | str, open_enum_validator(ConformancePackState)]
