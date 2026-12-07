from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRemediationExceptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRemediationExceptionsError:
    def map(self, status_code: int, content: bytes) -> PutRemediationExceptionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_remediation_exceptions_error_mapper: Final[
    ErrorMapper[PutRemediationExceptionsErrorBody]
] = _PutRemediationExceptionsError()
