from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDeliveryChannelsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDeliveryChannelsError:
    def map(self, status_code: int, content: bytes) -> DescribeDeliveryChannelsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_delivery_channels_error_mapper: Final[
    ErrorMapper[DescribeDeliveryChannelsErrorBody]
] = _DescribeDeliveryChannelsError()
