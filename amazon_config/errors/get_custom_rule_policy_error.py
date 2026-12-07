from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCustomRulePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCustomRulePolicyError:
    def map(self, status_code: int, content: bytes) -> GetCustomRulePolicyErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_custom_rule_policy_error_mapper: Final[ErrorMapper[GetCustomRulePolicyErrorBody]] = _GetCustomRulePolicyError()
