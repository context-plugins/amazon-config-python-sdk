from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopConfigurationRecorderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopConfigurationRecorderError:
    def map(self, status_code: int, content: bytes) -> StopConfigurationRecorderErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_configuration_recorder_error_mapper: Final[
    ErrorMapper[StopConfigurationRecorderErrorBody]
] = _StopConfigurationRecorderError()
