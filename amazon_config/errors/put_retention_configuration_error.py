from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRetentionConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRetentionConfigurationError:
    def map(self, status_code: int, content: bytes) -> PutRetentionConfigurationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_retention_configuration_error_mapper: Final[
    ErrorMapper[PutRetentionConfigurationErrorBody]
] = _PutRetentionConfigurationError()
