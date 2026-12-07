from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteConfigurationRecorderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteConfigurationRecorderError:
    def map(self, status_code: int, content: bytes) -> DeleteConfigurationRecorderErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_configuration_recorder_error_mapper: Final[
    ErrorMapper[DeleteConfigurationRecorderErrorBody]
] = _DeleteConfigurationRecorderError()
