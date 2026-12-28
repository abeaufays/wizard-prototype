from typing import TYPE_CHECKING

from wizard_prototype.game import wizard
from wizard_prototype.game.outcome import Outcome

if TYPE_CHECKING:
    from wizard_prototype.game.spells import objects


class GameState:
    def __init__(self) -> None:
        self.active_spells: list[objects.ActiveSpell] = []
        self.player = wizard.Wizard(position=(5, 5))
        self.latest_outcome: Outcome | None = None

    def update(self, cmd: str) -> None:
        outcome = self.player.handle_input(cmd, self)
        self.latest_outcome = outcome
        if outcome is not Outcome.PREPARING:
            self.player.preparation = None
        if outcome is Outcome.INVALID_INPUT:
            self.player.life -= 1
        if outcome in (Outcome.SUCCESS, Outcome.INVALID_INPUT):
            self.new_turn()

    def new_turn(self) -> None:
        # The casting turn is the first visible turn.
        self.active_spells = [
            spell for spell in self.active_spells if spell.age < spell.lifetime
        ]
        for spell in self.active_spells:
            spell.advance()
