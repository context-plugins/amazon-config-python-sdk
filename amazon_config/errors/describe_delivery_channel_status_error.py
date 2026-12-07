from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDeliveryChannelStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDeliveryChannelStatusError:
    def map(self, status_code: int, content: bytes) -> DescribeDeliveryChannelStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_delivery_channel_status_error_mapper: Final[
    ErrorMapper[DescribeDeliveryChannelStatusErrorBody]
] = _DescribeDeliveryChannelStatusError()
