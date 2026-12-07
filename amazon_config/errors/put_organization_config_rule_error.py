from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutOrganizationConfigRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutOrganizationConfigRuleError:
    def map(self, status_code: int, content: bytes) -> PutOrganizationConfigRuleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_organization_config_rule_error_mapper: Final[
    ErrorMapper[PutOrganizationConfigRuleErrorBody]
] = _PutOrganizationConfigRuleError()
