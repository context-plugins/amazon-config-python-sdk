from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteServiceLinkedConfigurationRecorderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteServiceLinkedConfigurationRecorderError:
    def map(self, status_code: int, content: bytes) -> DeleteServiceLinkedConfigurationRecorderErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_service_linked_configuration_recorder_error_mapper: Final[
    ErrorMapper[DeleteServiceLinkedConfigurationRecorderErrorBody]
] = _DeleteServiceLinkedConfigurationRecorderError()
