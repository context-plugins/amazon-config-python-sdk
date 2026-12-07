from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecordingScopeConfigurationRecorderSummary(str, Enum):
    """Indicates whether the ConfigurationItems in scope for the configuration recorder are recorded for free (INTERNAL)
    or if you are charged a service fee for recording (PAID)."""

    INTERNAL = "INTERNAL"
    PAID = "PAID"

    __str__ = str.__str__


RecordingScopeConfigurationRecorderSummaryOrStr: TypeAlias = Annotated[
    RecordingScopeConfigurationRecorderSummary | str, open_enum_validator(RecordingScopeConfigurationRecorderSummary)
]
