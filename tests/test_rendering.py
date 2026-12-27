import unittest
from unittest.mock import Mock, call

from wizard_prototype.game.state import GameState
from wizard_prototype.rendering import Renderer


class RenderingTests(unittest.TestCase):
    def test_redirect_labels_overlay_spells_until_selection(self):
        screen = Mock()
        screen.getmaxyx.return_value = (20, 40)
        renderer = Renderer(screen)
        game = GameState()
        for key in "blfbjinfds":
            game.update(key)
        renderer.update(game)
        self.assertEqual(screen.addstr.call_args_list[-2:], [
            call(7, 10, "a "), call(5, 16, "s ")
        ])
        game.update("s")
        screen.reset_mock()
        renderer.update(game)
        self.assertNotIn(call(5, 16, "s "), screen.addstr.call_args_list)
        game.update("k")
        self.assertEqual(game.active_spells[0].position, (4, 8))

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
