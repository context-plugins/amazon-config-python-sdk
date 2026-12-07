from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartResourceEvaluationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartResourceEvaluationError:
    def map(self, status_code: int, content: bytes) -> StartResourceEvaluationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_resource_evaluation_error_mapper: Final[
    ErrorMapper[StartResourceEvaluationErrorBody]
] = _StartResourceEvaluationError()
