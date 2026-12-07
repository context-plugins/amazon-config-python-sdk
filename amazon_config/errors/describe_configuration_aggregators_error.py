from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeConfigurationAggregatorsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeConfigurationAggregatorsError:
    def map(self, status_code: int, content: bytes) -> DescribeConfigurationAggregatorsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_configuration_aggregators_error_mapper: Final[
    ErrorMapper[DescribeConfigurationAggregatorsErrorBody]
] = _DescribeConfigurationAggregatorsError()
