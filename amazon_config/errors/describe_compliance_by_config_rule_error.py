from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeComplianceByConfigRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeComplianceByConfigRuleError:
    def map(self, status_code: int, content: bytes) -> DescribeComplianceByConfigRuleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_compliance_by_config_rule_error_mapper: Final[
    ErrorMapper[DescribeComplianceByConfigRuleErrorBody]
] = _DescribeComplianceByConfigRuleError()
