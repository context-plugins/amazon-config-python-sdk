from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetComplianceDetailsByConfigRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetComplianceDetailsByConfigRuleError:
    def map(self, status_code: int, content: bytes) -> GetComplianceDetailsByConfigRuleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_compliance_details_by_config_rule_error_mapper: Final[
    ErrorMapper[GetComplianceDetailsByConfigRuleErrorBody]
] = _GetComplianceDetailsByConfigRuleError()
