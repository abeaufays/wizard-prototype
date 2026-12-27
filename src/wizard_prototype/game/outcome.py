from enum import Enum, auto


class Kind(Enum):
    IGNORED = auto()
    PREPARING = auto()
    CANCELLED = auto()
    SUCCESS = auto()
    UNAVAILABLE_ACTION = auto()
    FAILED_ACTION = auto()
    INVALID_INPUT = auto()


class Outcome(Enum):
    IGNORED = Kind.IGNORED
    PREPARING = Kind.PREPARING
    CANCELLED = Kind.CANCELLED
    SUCCESS = Kind.SUCCESS
    NO_PROJECTILES = Kind.UNAVAILABLE_ACTION, "No eligible projectile"
    RANK_OUT_OF_RANGE = Kind.FAILED_ACTION, "No projectile at that rank"
    INVALID_LABEL = Kind.INVALID_INPUT, "Unknown projectile label"
    INVALID_RANK = Kind.INVALID_INPUT, "Rank must be positive"
    INVALID_SELECTOR = Kind.INVALID_INPUT, "Unknown projectile selector"
    EXPECTED_DIRECTION = Kind.INVALID_INPUT, "Expected a direction"
    INVALID_MOTION = Kind.INVALID_INPUT, "Invalid motion"
    EXPECTED_ELEMENT = Kind.INVALID_INPUT, "Expected an element"

    def __init__(self, kind: Kind, reason: str | None = None):
        self.kind = kind
        self.reason = reason
