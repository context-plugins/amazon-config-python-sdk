from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Provider(str, Enum):
    """The third-party cloud service provider. Valid values: AZURE – The connector is for Microsoft Azure GCP – The
    connector is for Google Cloud"""

    AZURE = "AZURE"
    GCP = "GCP"

    __str__ = str.__str__


ProviderOrStr: TypeAlias = Annotated[Provider | str, open_enum_validator(Provider)]
