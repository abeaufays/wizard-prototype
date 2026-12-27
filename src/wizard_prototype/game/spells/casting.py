from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING

from wizard_prototype.game.direction import Direction, Motion
from wizard_prototype.game.spells import objects

if TYPE_CHECKING:
    from wizard_prototype.game.wizard import Wizard


class Form(Enum):
    BALL = "ball"
    RAY = "ray"
    NOVA = "nova"


@dataclass
class SpellPreparation:
    form: Form
    direction: Direction | None = None
    motion: Motion | None = None

    def __post_init__(self) -> None:
        if self.form is Form.NOVA:
            self.motion = Motion()

    def cast(
        self, caster: "Wizard", element: objects.Element
    ) -> objects.ActiveSpell | None:
        if self.form is Form.NOVA:
            center = caster.position
            assert self.motion is not None
            if self.motion.direction is not None:
                center = self.motion.destination(center)
            elif self.motion.distance is not None:
                return None
            return objects.Nova(caster, element, center)
        if self.direction is None:
            return None
        match self.form:
            case Form.BALL:
                return objects.Projectile(caster, self.direction.value, element)
            case Form.RAY:
                return objects.Ray(caster, self.direction.value, element)
        return None
