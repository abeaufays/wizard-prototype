from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Outcome:
    kind: Literal["success", "cancelled", "invalid input", "unavailable action", "failed action"]
    reason: str | None = None
