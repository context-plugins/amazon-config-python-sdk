from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutExternalEvaluationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutExternalEvaluationError:
    def map(self, status_code: int, content: bytes) -> PutExternalEvaluationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_external_evaluation_error_mapper: Final[ErrorMapper[PutExternalEvaluationErrorBody]] = _PutExternalEvaluationError()
