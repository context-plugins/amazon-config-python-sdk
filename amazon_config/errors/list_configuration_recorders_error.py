from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListConfigurationRecordersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListConfigurationRecordersError:
    def map(self, status_code: int, content: bytes) -> ListConfigurationRecordersErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_configuration_recorders_error_mapper: Final[
    ErrorMapper[ListConfigurationRecordersErrorBody]
] = _ListConfigurationRecordersError()
