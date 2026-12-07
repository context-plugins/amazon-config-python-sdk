from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeOrganizationConfigRuleStatusesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeOrganizationConfigRuleStatusesError:
    def map(self, status_code: int, content: bytes) -> DescribeOrganizationConfigRuleStatusesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_organization_config_rule_statuses_error_mapper: Final[
    ErrorMapper[DescribeOrganizationConfigRuleStatusesErrorBody]
] = _DescribeOrganizationConfigRuleStatusesError()
