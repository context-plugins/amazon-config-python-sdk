from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartConfigurationRecorderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartConfigurationRecorderError:
    def map(self, status_code: int, content: bytes) -> StartConfigurationRecorderErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_configuration_recorder_error_mapper: Final[
    ErrorMapper[StartConfigurationRecorderErrorBody]
] = _StartConfigurationRecorderError()
