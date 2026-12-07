from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutEvaluationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutEvaluationsError:
    def map(self, status_code: int, content: bytes) -> PutEvaluationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_evaluations_error_mapper: Final[ErrorMapper[PutEvaluationsErrorBody]] = _PutEvaluationsError()
