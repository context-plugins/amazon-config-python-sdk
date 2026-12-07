from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRemediationExecutionStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRemediationExecutionStatusError:
    def map(self, status_code: int, content: bytes) -> DescribeRemediationExecutionStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_remediation_execution_status_error_mapper: Final[
    ErrorMapper[DescribeRemediationExecutionStatusErrorBody]
] = _DescribeRemediationExecutionStatusError()
