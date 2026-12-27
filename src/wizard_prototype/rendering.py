import curses

from wizard_prototype.game import state
from wizard_prototype.utils import Vec2D


class Renderer:
    def __init__(self, stdscr: curses.window):
        self.stdscr = stdscr

    def update(self, game_state: state.GameState):
        self.stdscr.clear()

        self._draw_character(game_state.player.position, "")

        for spell in game_state.tangible_spells:
            for position in spell.affected_tiles():
                self._draw_character(position, spell.display())  # TODO

    def _draw_character(self, position: Vec2D, char: str) -> None:
        row, column = position
        height, width = self.stdscr.getmaxyx()
        # Leave a blank column so Rex can render Nerd Font icons at full width.
        if 0 <= row < height and 0 <= column < width // 2:
            self.stdscr.addstr(row, column * 2, char)
