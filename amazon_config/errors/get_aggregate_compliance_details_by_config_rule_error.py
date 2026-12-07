from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAggregateComplianceDetailsByConfigRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAggregateComplianceDetailsByConfigRuleError:
    def map(self, status_code: int, content: bytes) -> GetAggregateComplianceDetailsByConfigRuleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_aggregate_compliance_details_by_config_rule_error_mapper: Final[
    ErrorMapper[GetAggregateComplianceDetailsByConfigRuleErrorBody]
] = _GetAggregateComplianceDetailsByConfigRuleError()
