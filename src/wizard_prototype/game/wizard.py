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
                return Outcome.SUCCESS
            if cmd == "p":
                push = Push(game.active_spells)
                if not push.candidates:
                    return Outcome.IGNORED
                self.preparation = push
            elif cmd == "t":
                self.preparation = direction.Motion()
            elif form := FORMS.get(cmd):
                self.preparation = SpellPreparation(form)
            else:
                return Outcome.IGNORED
            return Outcome.PREPARING

        if cmd == " ":
            return Outcome.CANCELLED

        if isinstance(preparation, Push):
            if preparation.target is None:
                if preparation.select(cmd, self.position):
                    return Outcome.PREPARING
                return Outcome.BLUNDER
            if not direction.is_direction(cmd):
                return Outcome.BLUNDER
            preparation.target.direction = direction.to_direction(cmd).value
            return Outcome.SUCCESS

        if isinstance(preparation, direction.Motion):
            if not preparation.accept(cmd):
                return Outcome.BLUNDER
            if preparation.direction is None:
                return Outcome.PREPARING
            self.position = preparation.destination(self.position)
            return Outcome.SUCCESS

        if preparation.motion is not None:
            if preparation.motion.accept(cmd):
                return Outcome.PREPARING
        elif preparation.direction is None and direction.is_direction(cmd):
            preparation.direction = direction.to_direction(cmd)
            return Outcome.PREPARING

        element = ELEMENTS.get(cmd)
        spell = preparation.cast(self, element) if element else None
        if spell is None:
            return Outcome.BLUNDER
        game.active_spells.append(spell)
        return Outcome.SUCCESS
