from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeConfigurationRecorderStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeConfigurationRecorderStatusError:
    def map(self, status_code: int, content: bytes) -> DescribeConfigurationRecorderStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_configuration_recorder_status_error_mapper: Final[
    ErrorMapper[DescribeConfigurationRecorderStatusErrorBody]
] = _DescribeConfigurationRecorderStatusError()
