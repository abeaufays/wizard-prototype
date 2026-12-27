from typing import TYPE_CHECKING

from wizard_prototype.game import wizard

if TYPE_CHECKING:
    from wizard_prototype.game.spells import objects


class GameState:
    def __init__(self) -> None:
        self.active_spells: list[objects.ActiveSpell] = []
        self.player = wizard.Wizard(position=(5, 5))

    def update(self, cmd: str):
        if self.player.handle_input(cmd, self):
            self.new_turn()

    def new_turn(self):
        expired_spells = []

        for spell in self.active_spells:
            spell.update()
            if spell.lifetime() < 0:
                expired_spells.append(spell)

        for expired_spell in expired_spells:
            self.active_spells.remove(expired_spell)
