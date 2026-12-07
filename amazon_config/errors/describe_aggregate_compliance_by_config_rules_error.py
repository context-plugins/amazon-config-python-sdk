from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAggregateComplianceByConfigRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAggregateComplianceByConfigRulesError:
    def map(self, status_code: int, content: bytes) -> DescribeAggregateComplianceByConfigRulesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_aggregate_compliance_by_config_rules_error_mapper: Final[
    ErrorMapper[DescribeAggregateComplianceByConfigRulesErrorBody]
] = _DescribeAggregateComplianceByConfigRulesError()
