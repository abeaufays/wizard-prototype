import unittest
from unittest.mock import Mock, call

from wizard_prototype.game.state import GameState
from wizard_prototype.rendering import Renderer


class RenderingTests(unittest.TestCase):
    def test_emoji_tiles_fit_without_writing_the_bottom_right_cell(self):
        screen = Mock()
        screen.getmaxyx.return_value = (6, 14)
        game = GameState()
        for key in "blf":
            game.update(key)
        renderer = Renderer(screen)
        renderer.update(game)
        screen.addstr.assert_called_once_with(5, 10, "🧙")

        screen.getmaxyx.return_value = (7, 14)
        renderer.update(game)
        self.assertEqual(screen.addstr.call_args, call(5, 12, "🔥"))
