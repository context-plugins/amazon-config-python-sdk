from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRemediationConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRemediationConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteRemediationConfigurationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_remediation_configuration_error_mapper: Final[
    ErrorMapper[DeleteRemediationConfigurationErrorBody]
] = _DeleteRemediationConfigurationError()
