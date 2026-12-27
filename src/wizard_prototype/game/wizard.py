from typing import TYPE_CHECKING

from wizard_prototype import utils
from wizard_prototype.game import direction
from wizard_prototype.game.outcome import Outcome
from wizard_prototype.game.push import Push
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
        self.preparation: SpellPreparation | direction.Motion | Push | None = None

    def handle_input(self, cmd: str, game: "GameState") -> Outcome:
        preparation = self.preparation
        if preparation is None:
            if direction.is_direction(cmd):
                self.position = utils.add(self.position, direction.to_direction(cmd).value)
                return Outcome("success")
            if cmd == "p":
                push = Push(game.active_spells)
                if not push.candidates:
                    return Outcome("unavailable action", "No eligible projectile")
                self.preparation = push
            elif cmd == "t":
                self.preparation = direction.Motion()
            elif form := FORMS.get(cmd):
                self.preparation = SpellPreparation(form)
            else:
                return Outcome("ignored")
            return Outcome("preparing")

        if cmd == " ":
            return Outcome("cancelled")

        if isinstance(preparation, Push):
            if preparation.target is None:
                return preparation.select(cmd, self.position)
            if not direction.is_direction(cmd):
                return Outcome("invalid input", "Expected a direction")
            preparation.target.direction = direction.to_direction(cmd).value
            return Outcome("success")

        if isinstance(preparation, direction.Motion):
            if not preparation.accept(cmd):
                return Outcome("invalid input", "Expected a motion")
            if preparation.direction is None:
                return Outcome("preparing")
            self.position = preparation.destination(self.position)
            return Outcome("success")

        if preparation.motion is not None:
            if preparation.motion.accept(cmd):
                return Outcome("preparing")
            if preparation.motion.distance and preparation.motion.direction is None:
                return Outcome("invalid input", "Expected a direction")
        elif preparation.direction is None:
            if not direction.is_direction(cmd):
                return Outcome("invalid input", "Expected a direction")
            preparation.direction = direction.to_direction(cmd)
            return Outcome("preparing")

        element = ELEMENTS.get(cmd)
        if element is None:
            return Outcome("invalid input", "Expected an element")
        spell = preparation.cast(self, element)
        if spell is None:
            return Outcome("invalid input", "Expected a direction")
        game.active_spells.append(spell)
        return Outcome("success")
