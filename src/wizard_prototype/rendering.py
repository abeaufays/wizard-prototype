import curses

from wizard_prototype.game import state
from wizard_prototype.game.redirect import Redirect
from wizard_prototype.game.spells.objects import Element
from wizard_prototype.utils import Vec2D


GLYPHS = {Element.FIRE: "🔥", Element.ICE: "🧊", Element.AIR: "💨"}


class Renderer:
    def __init__(self, stdscr: curses.window):
        self.stdscr = stdscr

    def update(self, game_state: state.GameState):
        self.stdscr.clear()

        self._draw_character(game_state.player.position, "🧙")

        for spell in game_state.active_spells:
            for position in spell.affected_tiles():
                self._draw_character(position, GLYPHS[spell.element])

        preparation = game_state.player.preparation
        if isinstance(preparation, Redirect):
            for label, projectile in preparation.labels.items():
                self._draw_character(projectile.position, label + " ")

    def _draw_character(self, position: Vec2D, char: str) -> None:
        row, column = position
        height, width = self.stdscr.getmaxyx()
        # Curses raises when writing the bottom-right cell.
        if row == height - 1:
            width -= 1
        if 0 <= row < height and 0 <= column < width // 2:
            self.stdscr.addstr(row, column * 2, char)
