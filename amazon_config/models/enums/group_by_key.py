from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupByKey(str, Enum):
    """Groups the result based on ACCOUNT_ID or AWS_REGION."""

    ACCOUNT_ID = "ACCOUNT_ID"
    AWS_REGION = "AWS_REGION"

    __str__ = str.__str__


GroupByKeyOrStr: TypeAlias = Annotated[GroupByKey | str, open_enum_validator(GroupByKey)]
