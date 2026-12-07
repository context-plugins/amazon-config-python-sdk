from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRemediationConfigurationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRemediationConfigurationsError:
    def map(self, status_code: int, content: bytes) -> PutRemediationConfigurationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_remediation_configurations_error_mapper: Final[
    ErrorMapper[PutRemediationConfigurationsErrorBody]
] = _PutRemediationConfigurationsError()
