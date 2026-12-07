from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartConfigRulesEvaluationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartConfigRulesEvaluationError:
    def map(self, status_code: int, content: bytes) -> StartConfigRulesEvaluationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_config_rules_evaluation_error_mapper: Final[
    ErrorMapper[StartConfigRulesEvaluationErrorBody]
] = _StartConfigRulesEvaluationError()
