import abc
import math
from enum import Enum
from typing import TYPE_CHECKING

from wizard_prototype import utils


if TYPE_CHECKING:
    from wizard_prototype.game.wizard import Wizard


class Element(Enum):
    FIRE = "fire"
    ICE = "ice"
    AIR = "air"


class ActiveSpell(abc.ABC):
    def __init__(self, caster: "Wizard", element: Element) -> None:
        self.caster = caster
        self.origin = caster.position
        self.element = element

    @abc.abstractmethod
    def lifetime(self) -> int: ...

    @abc.abstractmethod
    def affected_tiles(self) -> list[utils.Vec2D]: ...

    @abc.abstractmethod
    def update(self) -> None: ...


class Projectile(ActiveSpell):
    def __init__(
        self, caster: "Wizard", direction: utils.Vec2D, element: Element
    ) -> None:
        super().__init__(caster, element)
        self.direction = direction
        self.position = self.origin
        self._lifetime = 10

    def lifetime(self) -> int:
        return self._lifetime

    def affected_tiles(self) -> list[utils.Vec2D]:
        return [self.position]

    def update(self) -> None:
        self.position = utils.add(self.position, self.direction)
        self._lifetime -= 1


class Ray(ActiveSpell):
    def __init__(
        self, caster: "Wizard", direction: utils.Vec2D, element: Element
    ) -> None:
        super().__init__(caster, element)
        self.direction = direction
        self.range = 5
        self._lifetime = 1

    def lifetime(self) -> int:
        return self._lifetime

    def affected_tiles(self) -> list[utils.Vec2D]:
        result = []
        for i in range(1, self.range + 1):
            result.append(utils.add(self.origin, utils.mult(self.direction, i)))
        return result

    def update(self) -> None:
        self._lifetime -= 1


class Nova(ActiveSpell):
    def __init__(self, caster: "Wizard", element: Element) -> None:
        super().__init__(caster, element)
        self._radius = 0

    def lifetime(self) -> int:
        return 2 - self._radius

    def affected_tiles(self) -> list[utils.Vec2D]:
        radius = self._radius
        if radius == 0:
            return []
        return [
            utils.add(self.origin, (row, column))
            for row in range(-radius, radius + 1)
            for column in range(-radius, radius + 1)
            if round(math.hypot(row, column)) == radius
        ]

    def update(self) -> None:
        self._radius += 1
