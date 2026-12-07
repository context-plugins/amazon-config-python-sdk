from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutThirdPartyServiceLinkedConfigurationRecorderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutThirdPartyServiceLinkedConfigurationRecorderError:
    def map(self, status_code: int, content: bytes) -> PutThirdPartyServiceLinkedConfigurationRecorderErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_third_party_service_linked_configuration_recorder_error_mapper: Final[
    ErrorMapper[PutThirdPartyServiceLinkedConfigurationRecorderErrorBody]
] = _PutThirdPartyServiceLinkedConfigurationRecorderError()
