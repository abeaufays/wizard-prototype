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
            if element := ELEMENTS.get(cmd):
                self.preparation = SpellPreparation(element)
            return False

        if cmd == " ":
            self.preparation = None
            return preparation.form is None

        aim = None
        if preparation.form is None and cmd in FORMS:
            preparation.form = FORMS[cmd]
        elif preparation.form is not None and direction.is_direction(cmd):
            aim = direction.to_direction(cmd)
        else:
            self.life -= 1
            self.preparation = None
            return True

        spell = preparation.cast(self, aim)
        if spell is None:
            return False
        game.active_spells.append(spell)
        self.preparation = None
        return True
