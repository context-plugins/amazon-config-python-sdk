from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteConfigRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteConfigRuleError:
    def map(self, status_code: int, content: bytes) -> DeleteConfigRuleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_config_rule_error_mapper: Final[ErrorMapper[DeleteConfigRuleErrorBody]] = _DeleteConfigRuleError()
