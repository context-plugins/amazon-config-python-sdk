from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetResourceConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetResourceConfigError:
    def map(self, status_code: int, content: bytes) -> BatchGetResourceConfigErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_resource_config_error_mapper: Final[
    ErrorMapper[BatchGetResourceConfigErrorBody]
] = _BatchGetResourceConfigError()
