from dataclasses import dataclass
from enum import Enum

from wizard_prototype import utils


class Direction(Enum):
    UP = (-1, 0)
    RIGHT = (0, 1)
    DOWN = (1, 0)
    LEFT = (0, -1)


def is_direction(cmd: str) -> bool:
    return len(cmd) == 1 and cmd in "hjkl"


@dataclass
class Motion:
    distance: int | None = None
    direction: Direction | None = None

    def accept(self, cmd: str) -> bool:
        if self.direction is not None:
            return False
        if is_direction(cmd):
            self.direction = to_direction(cmd)
            return True
        if cmd.isascii() and cmd.isdigit():
            distance = (self.distance or 0) * 10 + int(cmd)
            if distance:
                self.distance = distance
                return True
        return False

    def destination(self, origin: utils.Vec2D) -> utils.Vec2D:
        assert self.direction is not None
        return utils.add(origin, utils.mult(self.direction.value, self.distance or 1))


def to_direction(cmd: str) -> Direction:
    match cmd:
        case "h":
            return Direction.LEFT
        case "j":
            return Direction.DOWN
        case "k":
            return Direction.UP
        case "l":
            return Direction.RIGHT
        case _:
            raise ValueError
