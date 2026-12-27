from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Outcome:
    kind: Literal["success", "unavailable action", "invalid input", "failed action"]
    reason: str | None = None
