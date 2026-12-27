from typing import TYPE_CHECKING

from wizard_prototype.game import wizard

if TYPE_CHECKING:
    from wizard_prototype.game.spells import objects


class GameState:
    def __init__(self) -> None:
        self.tangible_spells: list[objects.SpellObject] = []
        self.player = wizard.Wizard(position=(5, 5))

    def update(self, cmd: str):
        self.player.handle_input(cmd, self)

    def new_turn(self):
        expired_spells = []

        for spell in self.tangible_spells:
            spell.update()
            if spell.lifetime() < 0:
                expired_spells.append(spell)

        for expired_spell in expired_spells:
            self.tangible_spells.remove(expired_spell)
