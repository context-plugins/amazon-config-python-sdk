from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecordingScope(str, Enum):
    """Specifies whether the ConfigurationItems in scope for the specified configuration recorder are recorded for free
    (INTERNAL) or if it impacts the costs to your bill (PAID)."""

    INTERNAL = "INTERNAL"
    PAID = "PAID"

    __str__ = str.__str__


RecordingScopeOrStr: TypeAlias = Annotated[RecordingScope | str, open_enum_validator(RecordingScope)]
