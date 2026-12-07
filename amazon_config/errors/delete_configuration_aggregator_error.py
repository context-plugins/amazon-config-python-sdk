from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteConfigurationAggregatorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteConfigurationAggregatorError:
    def map(self, status_code: int, content: bytes) -> DeleteConfigurationAggregatorErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_configuration_aggregator_error_mapper: Final[
    ErrorMapper[DeleteConfigurationAggregatorErrorBody]
] = _DeleteConfigurationAggregatorError()
