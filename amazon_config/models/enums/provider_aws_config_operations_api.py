from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProviderAwsConfigOperationsApi(str, Enum):
    """For service-linked configuration recorders that record resources from a third-party cloud service provider,
    indicates the cloud service provider. Valid values: AZURE – The recorder records resources from Microsoft Azure GCP
    – The recorder records resources from Google Cloud"""

    AZURE = "AZURE"
    GCP = "GCP"

    __str__ = str.__str__


ProviderAwsConfigOperationsApiOrStr: TypeAlias = Annotated[
    ProviderAwsConfigOperationsApi | str, open_enum_validator(ProviderAwsConfigOperationsApi)
]
