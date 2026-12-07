from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateResourceTypesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateResourceTypesError:
    def map(self, status_code: int, content: bytes) -> DisassociateResourceTypesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_resource_types_error_mapper: Final[
    ErrorMapper[DisassociateResourceTypesErrorBody]
] = _DisassociateResourceTypesError()
