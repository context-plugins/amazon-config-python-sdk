from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeliverConfigSnapshot2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeliverConfigSnapshot2Error:
    def map(self, status_code: int, content: bytes) -> DeliverConfigSnapshot2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deliver_config_snapshot2_error_mapper: Final[
    ErrorMapper[DeliverConfigSnapshot2ErrorBody]
] = _DeliverConfigSnapshot2Error()
