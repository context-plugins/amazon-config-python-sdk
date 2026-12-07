from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteOrganizationConfigRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteOrganizationConfigRuleError:
    def map(self, status_code: int, content: bytes) -> DeleteOrganizationConfigRuleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_organization_config_rule_error_mapper: Final[
    ErrorMapper[DeleteOrganizationConfigRuleErrorBody]
] = _DeleteOrganizationConfigRuleError()
