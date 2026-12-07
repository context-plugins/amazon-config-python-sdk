from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeliverConfigSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeliverConfigSnapshotError:
    def map(self, status_code: int, content: bytes) -> DeliverConfigSnapshotErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deliver_config_snapshot_error_mapper: Final[ErrorMapper[DeliverConfigSnapshotErrorBody]] = _DeliverConfigSnapshotError()
