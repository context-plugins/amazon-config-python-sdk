from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutServiceLinkedConfigurationRecorderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutServiceLinkedConfigurationRecorderError:
    def map(self, status_code: int, content: bytes) -> PutServiceLinkedConfigurationRecorderErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_service_linked_configuration_recorder_error_mapper: Final[
    ErrorMapper[PutServiceLinkedConfigurationRecorderErrorBody]
] = _PutServiceLinkedConfigurationRecorderError()
