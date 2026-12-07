from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetOrganizationCustomRulePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetOrganizationCustomRulePolicyError:
    def map(self, status_code: int, content: bytes) -> GetOrganizationCustomRulePolicyErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_organization_custom_rule_policy_error_mapper: Final[
    ErrorMapper[GetOrganizationCustomRulePolicyErrorBody]
] = _GetOrganizationCustomRulePolicyError()
