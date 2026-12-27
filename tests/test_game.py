import unittest

from wizard_prototype.game.spells.objects import Element
from wizard_prototype.game.state import GameState


class GameTests(unittest.TestCase):
    def setUp(self):
        self.game = GameState()

    def play(self, keys):
        for key in keys:
            self.game.update(key)
        return [spell.affected_tiles() for spell in self.game.active_spells]

    def test_ball_moves_on_cast_and_lasts_ten_turns(self):
        self.assertEqual(self.play("fbl"), [[(5, 6)]])
        spell = self.game.active_spells[0]
        self.assertIs(spell.caster, self.game.player)
        self.assertIs(spell.element, Element.FIRE)
        self.assertEqual(self.play("k" * 9), [[(5, 15)]])
        self.assertEqual(self.game.player.position, (-4, 5))
        self.assertEqual(self.play("j"), [])

    def test_ray_lasts_one_turn(self):
        self.assertEqual(self.play("irk"), [[(row, 5) for row in range(4, -1, -1)]])
        self.assertEqual(self.play("h"), [])

    def test_nova_expands_from_cast_position(self):
        ring, = self.play("an")
        self.assertEqual(len(ring), 8)
        self.assertNotIn((5, 5), ring)
        ring, = self.play("l")
        self.assertIn((5, 3), ring)
        self.assertNotIn((5, 4), ring)
        self.assertEqual(self.play("l"), [])

    def test_cancel_costs_a_turn_only_at_form_prompt(self):
        self.assertEqual(self.play("fblib "), [[(5, 6)]])
        self.assertEqual(self.play("i "), [[(5, 7)]])
        self.assertEqual(self.game.player.life, 10)

    def test_invalid_choices_cost_life_and_end_preparation(self):
        self.assertEqual(self.play("xfkabr"), [])
        self.assertEqual(self.game.player.life, 8)
        self.assertEqual(self.play("fbl"), [[(5, 6)]])
