from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventSource(str, Enum):
    """The source of the event, such as an Amazon Web Services service, that triggers Config to evaluate your Amazon Web
    Services resources."""

    AWS_CONFIG = "aws.config"

    __str__ = str.__str__


EventSourceOrStr: TypeAlias = Annotated[EventSource | str, open_enum_validator(EventSource)]
