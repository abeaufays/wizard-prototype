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
        self.age = 0

    lifetime: int

    def advance(self) -> None:
        self.age += 1

    @abc.abstractmethod
    def affected_tiles(self) -> list[utils.Vec2D]: ...


class Projectile(ActiveSpell):
    lifetime = 10

    def __init__(
        self, caster: "Wizard", direction: utils.Vec2D, element: Element
    ) -> None:
        super().__init__(caster, element)
        self.direction = direction
        self.position = self.origin

    def advance(self) -> None:
        super().advance()
        self.position = utils.add(self.position, self.direction)

    def affected_tiles(self) -> list[utils.Vec2D]:
        return [self.position]


class Ray(ActiveSpell):
    lifetime = 1

    def __init__(
        self, caster: "Wizard", direction: utils.Vec2D, element: Element
    ) -> None:
        super().__init__(caster, element)
        self.direction = direction
        self.range = 5

    def affected_tiles(self) -> list[utils.Vec2D]:
        result = []
        for i in range(1, self.range + 1):
            result.append(utils.add(self.origin, utils.mult(self.direction, i)))
        return result


class Nova(ActiveSpell):
    lifetime = 2

    def __init__(self, caster: "Wizard", element: Element, center: utils.Vec2D) -> None:
        super().__init__(caster, element)
        self.origin = center

    def affected_tiles(self) -> list[utils.Vec2D]:
        radius = self.age
        if radius == 0:
            return []
        return [
            utils.add(self.origin, (row, column))
            for row in range(-radius, radius + 1)
            for column in range(-radius, radius + 1)
            if round(math.hypot(row, column)) == radius
        ]
