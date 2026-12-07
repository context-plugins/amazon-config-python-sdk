from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetOrganizationConfigRuleDetailedStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetOrganizationConfigRuleDetailedStatusError:
    def map(self, status_code: int, content: bytes) -> GetOrganizationConfigRuleDetailedStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_organization_config_rule_detailed_status_error_mapper: Final[
    ErrorMapper[GetOrganizationConfigRuleDetailedStatusErrorBody]
] = _GetOrganizationConfigRuleDetailedStatusError()
