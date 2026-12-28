from typing import TYPE_CHECKING

from wizard_prototype import utils
from wizard_prototype.game import direction
from wizard_prototype.game.push import Push
from wizard_prototype.game.spells.casting import Form, SpellPreparation
from wizard_prototype.game.spells.objects import Element
from wizard_prototype.game.outcome import Kind, Outcome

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
                return Outcome(Kind.SUCCESS)
            if cmd == "p":
                push = Push(game.active_spells)
                if not push.candidates:
                    return Outcome(Kind.UNAVAILABLE_ACTION, "No eligible projectile")
                self.preparation = push
            elif cmd == "t":
                self.preparation = direction.Motion()
            elif form := FORMS.get(cmd):
                self.preparation = SpellPreparation(form)
            else:
                return Outcome(Kind.IGNORED)
            return Outcome(Kind.PREPARING)

        if cmd == " ":
            return Outcome(Kind.CANCELLED)

        if isinstance(preparation, Push):
            if preparation.target is None:
                return preparation.select(cmd, self.position)
            if not direction.is_direction(cmd):
                return Outcome(Kind.INVALID_INPUT, "Expected a direction")
            preparation.target.direction = direction.to_direction(cmd).value
            return Outcome(Kind.SUCCESS)

        if isinstance(preparation, direction.Motion):
            if not preparation.accept(cmd):
                return Outcome(Kind.INVALID_INPUT, "Expected a distance or direction")
            elif preparation.direction is None:
                return Outcome(Kind.PREPARING)
            else:
                self.position = preparation.destination(self.position)
            return Outcome(Kind.SUCCESS)

        if preparation.motion is not None:
            if preparation.motion.accept(cmd):
                return Outcome(Kind.PREPARING)
        elif preparation.direction is None and direction.is_direction(cmd):
            preparation.direction = direction.to_direction(cmd)
            return Outcome(Kind.PREPARING)

        element = ELEMENTS.get(cmd)
        spell = preparation.cast(self, element) if element else None
        if spell is None:
            motion = preparation.motion
            if motion and motion.direction is None and motion.distance is None:
                reason = "Expected a motion or element"
            elif preparation.direction or (motion and motion.direction):
                reason = "Expected an element"
            else:
                reason = "Expected a direction"
            return Outcome(Kind.INVALID_INPUT, reason)
        game.active_spells.append(spell)
        return Outcome(Kind.SUCCESS)
