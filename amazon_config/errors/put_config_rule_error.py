from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutConfigRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutConfigRuleError:
    def map(self, status_code: int, content: bytes) -> PutConfigRuleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_config_rule_error_mapper: Final[ErrorMapper[PutConfigRuleErrorBody]] = _PutConfigRuleError()
