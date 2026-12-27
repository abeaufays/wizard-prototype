from typing import TYPE_CHECKING

from wizard_prototype.game.outcome import Outcome
from wizard_prototype import utils
from wizard_prototype.game import direction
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

    def handle_input(self, cmd: str, game: "GameState") -> Outcome | None:
        """Only completed actions and blunders produce an outcome."""
        preparation = self.preparation
        if preparation is None:
            if direction.is_direction(cmd):
                self.position = utils.add(self.position, direction.to_direction(cmd).value)
                return Outcome.SUCCESS
            if cmd == "p":
                push = Push(game.active_spells)
                if not push.candidates:
                    return Outcome.NO_ELIGIBLE_PROJECTILE
                self.preparation = push
            elif cmd == "t":
                self.preparation = direction.Motion()
            elif form := FORMS.get(cmd):
                self.preparation = SpellPreparation(form)
            return None

        if cmd == " ":
            self.preparation = None
            return None

        if isinstance(preparation, Push):
            if preparation.target is None:
                return preparation.select(cmd, self.position)
            if not direction.is_direction(cmd):
                return Outcome.EXPECTED_DIRECTION
            preparation.target.direction = direction.to_direction(cmd).value
            return Outcome.SUCCESS

        if isinstance(preparation, direction.Motion):
            if not preparation.accept(cmd):
                return Outcome.EXPECTED_MOTION
            if preparation.direction is None:
                return None
            self.position = preparation.destination(self.position)
            return Outcome.SUCCESS

        motion = preparation.motion
        if motion is not None:
            if motion.accept(cmd):
                return None
            if motion.distance is not None and motion.direction is None:
                return Outcome.EXPECTED_DIRECTION
        elif preparation.direction is None:
            if not direction.is_direction(cmd):
                return Outcome.EXPECTED_DIRECTION
            preparation.direction = direction.to_direction(cmd)
            return None

        element = ELEMENTS.get(cmd)
        if element is None:
            return Outcome.EXPECTED_ELEMENT
        spell = preparation.cast(self, element)
        if spell is None:
            return Outcome.EXPECTED_DIRECTION
        game.active_spells.append(spell)
        return Outcome.SUCCESS
