from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRetentionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRetentionConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteRetentionConfigurationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_retention_configuration_error_mapper: Final[
    ErrorMapper[DeleteRetentionConfigurationErrorBody]
] = _DeleteRetentionConfigurationError()
