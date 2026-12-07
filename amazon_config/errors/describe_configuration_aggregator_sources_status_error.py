from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeConfigurationAggregatorSourcesStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeConfigurationAggregatorSourcesStatusError:
    def map(self, status_code: int, content: bytes) -> DescribeConfigurationAggregatorSourcesStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_configuration_aggregator_sources_status_error_mapper: Final[
    ErrorMapper[DescribeConfigurationAggregatorSourcesStatusErrorBody]
] = _DescribeConfigurationAggregatorSourcesStatusError()
