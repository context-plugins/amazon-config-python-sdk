from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeConfigurationRecordersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeConfigurationRecordersError:
    def map(self, status_code: int, content: bytes) -> DescribeConfigurationRecordersErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_configuration_recorders_error_mapper: Final[
    ErrorMapper[DescribeConfigurationRecordersErrorBody]
] = _DescribeConfigurationRecordersError()
