from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRemediationExceptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRemediationExceptionsError:
    def map(self, status_code: int, content: bytes) -> DeleteRemediationExceptionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_remediation_exceptions_error_mapper: Final[
    ErrorMapper[DeleteRemediationExceptionsErrorBody]
] = _DeleteRemediationExceptionsError()
