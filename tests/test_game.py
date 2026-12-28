import unittest

from wizard_prototype.game.outcome import Kind, Outcome
from wizard_prototype.game.spells.objects import Element
from wizard_prototype.game.state import GameState


class GameTests(unittest.TestCase):
    def setUp(self):
        self.game = GameState()

    def play(self, keys):
        for key in keys:
            self.game.update(key)
        return [spell.affected_tiles() for spell in self.game.active_spells]

    def test_latest_outcome_tracks_each_key(self):
        for key, outcome in zip("b ?hb5", [
            Kind.PREPARING, Kind.CANCELLED, Kind.IGNORED,
            Kind.SUCCESS, Kind.PREPARING, Kind.INVALID_INPUT,
        ], strict=True):
            self.play(key)
            self.assertEqual(self.game.latest_outcome.kind, outcome)

    def test_blunder_reasons(self):
        self.play("p")
        self.assertEqual(self.game.latest_outcome, Outcome(
            Kind.UNAVAILABLE_ACTION, "No eligible projectile"
        ))
        self.assertIsNone(self.game.player.preparation)
        self.assertEqual(self.game.player.life, 10)

        self.play("blfp9n")
        self.assertEqual(self.game.latest_outcome, Outcome(
            Kind.FAILED_ACTION, "Rank exceeds the number of eligible projectiles"
        ))
        self.play("b5")
        self.assertEqual(self.game.latest_outcome, Outcome(
            Kind.INVALID_INPUT, "Expected a direction"
        ))
        self.play("?")
        self.assertIsNone(self.game.latest_outcome.reason)

    def test_push_with_a_very_large_rank_still_fails_normally(self):
        self.play("blfp" + "9" * 4301 + "n")
        self.assertEqual(self.game.latest_outcome.kind, Kind.FAILED_ACTION)

    def test_action_costs_and_cleanup(self):
        for keys, turns, penalty in [
            ("?", 0, 0), ("bl ", 0, 0), ("pn ", 0, 0), ("t5 ", 0, 0),
            ("h", 1, 0), ("blf", 1, 0), ("rki", 1, 0), ("nf", 1, 0),
            ("t5l", 1, 0), ("pnk", 1, 0),
            ("p9n", 1, 1), ("b5", 1, 1), ("tx", 1, 1),
        ]:
            with self.subTest(keys=keys):
                self.game = GameState()
                self.play("blf")
                ball = self.game.active_spells[0]
                self.play(keys[:-1])
                self.assertEqual(ball.age, 1)
                self.play(keys[-1])
                self.assertEqual(ball.age, 1 + turns)
                self.assertEqual(self.game.player.life, 10 - penalty)
                self.assertIsNone(self.game.player.preparation)

    def test_push_ranks_only_projectiles_and_waits_for_direction(self):
        self.play("blfnibjarkf")
        ball = self.game.active_spells[0]
        self.play("p2n")
        self.assertEqual(ball.position, (5, 9))
        self.play("k")
        self.assertEqual(ball.position, (4, 9))
        self.assertEqual(ball.age, 5)
        self.assertIs(self.game.active_spells[0], ball)
        self.assertIs(ball.caster, self.game.player)

    def test_push_oldest_and_closest(self):
        self.play("blfbjapok")
        self.assertEqual(self.play("pch"), [[(3, 7)], [(7, 4)]])

    def test_push_cancellation_and_invalid_rank(self):
        self.assertEqual(self.play("blfp pn "), [[(5, 6)]])
        self.assertEqual(self.game.player.life, 10)
        self.assertEqual(self.play("p2n"), [[(5, 7)]])
        self.assertEqual(self.game.player.life, 9)

    def test_label_cancel_and_invalid_label(self):
        self.assertEqual(self.play("blfps psa "), [[(5, 6)]])
        self.assertEqual(self.game.player.life, 10)
        self.assertEqual(self.play("psx"), [[(5, 7)]])
        self.assertEqual(self.game.player.life, 9)

    def test_no_push_after_final_step(self):
        self.play("blf" + "k" * 9 + "p")
        self.assertIsNone(self.game.player.preparation)
        self.assertEqual(self.play("j"), [])

    def test_teleport_spends_one_turn_only_on_direction(self):
        self.assertEqual(self.play("blft12"), [[(5, 6)]])
        self.assertEqual(self.game.player.position, (5, 5))
        self.assertEqual(self.play("l"), [[(5, 7)]])
        self.assertEqual(self.game.player.position, (5, 17))
        self.assertEqual(self.play("tk"), [[(5, 8)]])
        self.assertEqual(self.game.player.position, (4, 17))

    def test_cancel_teleport_discards_distance(self):
        self.assertEqual(self.play("blft5 "), [[(5, 6)]])
        self.play("th")
        self.assertEqual(self.game.player.position, (5, 4))
        self.assertEqual(self.game.player.life, 10)

    def test_ball_moves_on_cast_and_lasts_ten_turns(self):
        self.assertEqual(self.play("bl"), [])
        self.assertEqual(self.play("f"), [[(5, 6)]])
        spell = self.game.active_spells[0]
        self.assertIs(spell.caster, self.game.player)
        self.assertIs(spell.element, Element.FIRE)
        self.assertEqual(self.play("k" * 9), [[(5, 15)]])
        self.assertEqual(self.game.player.position, (-4, 5))
        self.assertEqual(self.play("j"), [])

    def test_ray_lasts_one_turn(self):
        self.assertEqual(self.play("rki"), [[(row, 5) for row in range(4, -1, -1)]])
        self.assertEqual(self.play("h"), [])

    def test_nova_expands_from_cast_position(self):
        ring, = self.play("na")
        self.assertEqual(len(ring), 8)
        self.assertNotIn((5, 5), ring)
        ring, = self.play("l")
        self.assertIn((5, 3), ring)
        self.assertNotIn((5, 4), ring)
        self.assertEqual(self.play("l"), [])

    def test_nova_motion_sets_center_without_moving_caster(self):
        for keys, center in [("nlf", (5, 6)), ("n5lf", (5, 10)), ("n12ki", (-7, 5))]:
            with self.subTest(keys=keys):
                self.play(keys)
                nova = self.game.active_spells[-1]
                self.assertEqual(nova.origin, center)
                self.assertIs(nova.caster, self.game.player)
                self.assertEqual(nova.caster.position, (5, 5))
                self.assertIn((center[0] + 1, center[1]), nova.affected_tiles())

    def test_invalid_motion_spends_one_turn_and_one_life(self):
        for keys in ["b2", "r2", "n0", "n5f", "n3j2", "t0", "t5f"]:
            with self.subTest(keys=keys):
                self.game = GameState()
                self.assertEqual(self.play("blf" + keys), [[(5, 7)]])
                self.assertEqual(self.game.player.life, 9)
                self.assertIsNone(self.game.player.preparation)

    def test_cancel_is_free_before_and_after_aiming(self):
        self.assertEqual(self.play("blfb rk n12 n5l "), [[(5, 6)]])
        self.assertEqual(self.game.player.life, 10)

    def test_invalid_choices_cost_life_and_end_preparation(self):
        self.assertEqual(self.play("xbfrkl"), [])
        self.assertEqual(self.game.player.life, 8)
        self.assertEqual(self.play("blf"), [[(5, 6)]])
