from enum import Enum, auto


class Outcome(Enum):
    IGNORED = auto()
    PREPARING = auto()
    CANCELLED = auto()
    SUCCESS = auto()
    INVALID_INPUT = auto()
