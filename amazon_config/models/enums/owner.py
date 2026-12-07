from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Owner(str, Enum):
    """Indicates whether Amazon Web Services or the customer owns and manages the Config rule. Config Managed Rules are
    predefined rules owned by Amazon Web Services. For more information, see Config Managed Rules in the Config
    developer guide. Config Custom Rules are rules that you can develop either with Guard (CUSTOM_POLICY) or Lambda
    (CUSTOM_LAMBDA). For more information, see Config Custom Rules in the Config developer guide."""

    CUSTOM_LAMBDA = "CUSTOM_LAMBDA"
    AWS = "AWS"
    CUSTOM_POLICY = "CUSTOM_POLICY"

    __str__ = str.__str__


OwnerOrStr: TypeAlias = Annotated[Owner | str, open_enum_validator(Owner)]
