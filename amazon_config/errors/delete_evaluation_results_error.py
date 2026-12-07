from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteEvaluationResultsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteEvaluationResultsError:
    def map(self, status_code: int, content: bytes) -> DeleteEvaluationResultsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_evaluation_results_error_mapper: Final[
    ErrorMapper[DeleteEvaluationResultsErrorBody]
] = _DeleteEvaluationResultsError()
