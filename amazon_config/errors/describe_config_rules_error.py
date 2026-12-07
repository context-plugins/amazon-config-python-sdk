from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeConfigRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeConfigRulesError:
    def map(self, status_code: int, content: bytes) -> DescribeConfigRulesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_config_rules_error_mapper: Final[ErrorMapper[DescribeConfigRulesErrorBody]] = _DescribeConfigRulesError()
