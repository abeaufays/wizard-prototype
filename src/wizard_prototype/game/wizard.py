from typing import TYPE_CHECKING

from wizard_prototype import utils
from wizard_prototype.game import direction
from wizard_prototype.game.redirect import Redirect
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
        self.preparation: SpellPreparation | direction.Motion | Redirect | None = None

    def handle_input(self, cmd: str, game: "GameState") -> bool:
        """Return whether the command spends a turn."""
        preparation = self.preparation
        if preparation is None:
            if direction.is_direction(cmd):
                self.position = utils.add(self.position, direction.to_direction(cmd).value)
                return True
            if cmd == "d":
                redirect = Redirect(game.active_spells)
                if redirect.candidates:
                    self.preparation = redirect
            elif cmd == "t":
                self.preparation = direction.Motion()
            elif form := FORMS.get(cmd):
                self.preparation = SpellPreparation(form)
            return False

        if cmd == " ":
            self.preparation = None
            return False

        if isinstance(preparation, Redirect):
            if preparation.target is None:
                if preparation.select(cmd, self.position):
                    return False
                self.life -= 1
            elif direction.is_direction(cmd):
                preparation.target.direction = direction.to_direction(cmd).value
            else:
                self.life -= 1
            self.preparation = None
            return True

        if isinstance(preparation, direction.Motion):
            if not preparation.accept(cmd):
                self.life -= 1
            elif preparation.direction is None:
                return False
            else:
                self.position = preparation.destination(self.position)
            self.preparation = None
            return True

        if preparation.motion is not None:
            if preparation.motion.accept(cmd):
                return False
        elif preparation.direction is None and direction.is_direction(cmd):
            preparation.direction = direction.to_direction(cmd)
            return False

        self.preparation = None
        element = ELEMENTS.get(cmd)
        spell = preparation.cast(self, element) if element else None
        if spell is None:
            self.life -= 1
        else:
            game.active_spells.append(spell)
        return True
