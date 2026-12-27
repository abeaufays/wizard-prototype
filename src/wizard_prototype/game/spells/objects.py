import abc
import math

from wizard_prototype import utils


class SpellObject(abc.ABC):
    def __init__(self, origin: utils.Vec2D, glyph: str) -> None:
        self.origin = origin
        self.glyph = glyph

    @abc.abstractmethod
    def lifetime(self) -> int: ...

    @abc.abstractmethod
    def affected_tiles(self) -> list[utils.Vec2D]: ...

    @abc.abstractmethod
    def update(self) -> None: ...

    def display(self) -> str:
        return self.glyph


class Projectile(SpellObject):
    def __init__(
        self, origin: utils.Vec2D, direction: utils.Vec2D, glyph: str
    ) -> None:
        super().__init__(origin, glyph)
        self.direction = direction
        self.position = origin
        self._lifetime = 10

    def lifetime(self) -> int:
        return self._lifetime

    def affected_tiles(self) -> list[utils.Vec2D]:
        return [self.position]

    def update(self) -> None:
        self.position = utils.add(self.position, self.direction)
        self._lifetime -= 1


class Ray(SpellObject):
    def __init__(
        self, origin: utils.Vec2D, direction: utils.Vec2D, glyph: str
    ) -> None:
        super().__init__(origin, glyph)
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


class Nova(SpellObject):
    def __init__(self, origin: utils.Vec2D, glyph: str) -> None:
        super().__init__(origin, glyph)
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
