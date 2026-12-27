from enum import Enum


class Outcome(Enum):
    SUCCESS = ("success", None)
    NO_ELIGIBLE_PROJECTILE = ("unavailable action", "No projectile can move")
    RANK_OUT_OF_RANGE = ("failed action", "No projectile at that rank")
    INVALID_SELECTOR = ("invalid input", "Expected a projectile selector")
    INVALID_LABEL = ("invalid input", "Unknown projectile label")
    INVALID_RANK = ("invalid input", "Ranks start at one")
    EXPECTED_DIRECTION = ("invalid input", "Expected a direction")
    EXPECTED_MOTION = ("invalid input", "Expected a distance or direction")
    EXPECTED_ELEMENT = ("invalid input", "Expected an element")

    def __init__(self, kind: str, reason: str | None):
        self.kind = kind
        self.reason = reason
