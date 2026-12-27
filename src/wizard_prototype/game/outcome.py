from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Outcome:
    kind: Literal[
        "ignored", "preparing", "cancelled", "success",
        "unavailable action", "failed action", "invalid input",
    ]
    reason: str | None = None
