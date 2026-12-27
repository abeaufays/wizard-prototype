from typing import TYPE_CHECKING

from wizard_prototype import utils
from wizard_prototype.game import direction
from wizard_prototype.game.spells.casting import Form, SpellPreparation
from wizard_prototype.game.spells.objects import Element

if TYPE_CHECKING:
    from wizard_prototype.game.state import GameState


ELEMENTS = {"f": Element.FIRE, "i": Element.ICE, "a": Element.AIR}
FORMS = {"b": Form.BALL, "r": Form.RAY, "n": Form.NOVA}


class Wizard:
    def __init__(self, position: utils.Vec2D) -> None:
        self.position = position
        self.life = 10
        self.preparation: SpellPreparation | None = None

    def handle_input(self, cmd: str, game: "GameState") -> bool:
        """Return whether the command spends a turn."""
        preparation = self.preparation
        if preparation is None:
            if direction.is_direction(cmd):
                self.position = utils.add(self.position, direction.to_direction(cmd).value)
                return True
            if form := FORMS.get(cmd):
                self.preparation = SpellPreparation(form)
            return False

        if cmd == " ":
            self.preparation = None
            return False

        if preparation.direction is None:
            if direction.is_direction(cmd):
                preparation.direction = direction.to_direction(cmd)
                return False
            if preparation.form is Form.NOVA and cmd.isascii() and cmd.isdigit():
                distance = (preparation.distance or 0) * 10 + int(cmd)
                if distance:
                    preparation.distance = distance
                    return False

        self.preparation = None
        element = ELEMENTS.get(cmd)
        spell = preparation.cast(self, element) if element else None
        if spell is None:
            self.life -= 1
        else:
            game.active_spells.append(spell)
        return True
