from dataclasses import dataclass
from enum import Enum, auto


class Kind(Enum):
    IGNORED = auto()
    PREPARING = auto()
    CANCELLED = auto()
    SUCCESS = auto()
    INVALID_INPUT = auto()
    UNAVAILABLE_ACTION = auto()
    FAILED_ACTION = auto()


@dataclass(frozen=True)
class Outcome:
    kind: Kind
    reason: str | None = None
