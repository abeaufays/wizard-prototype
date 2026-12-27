from __future__ import annotations

import abc
from enum import Enum
from typing import TYPE_CHECKING

from wizard_prototype import utils
from wizard_prototype.game import wizard
from wizard_prototype.game.spells import objects

if TYPE_CHECKING:
    from wizard_prototype.game import state


class Form(Enum):
    BALL = "ball"
    RAY = "ray"
    NOVA = "nova"


class SpellPreparation(abc.ABC):
    def __init__(self, caster: wizard.Wizard):
        self.caster: wizard.Wizard = caster

    def assign_form(self, form: Form):
        self.form = form

    def assign_direction(self, direction: utils.Vec2D):
        self.direction = direction

    @abc.abstractmethod
    def next_state(self) -> wizard.SpellCastingState | None: ...

    @abc.abstractmethod
    def effect(self, game_state: state.GameState): ...


class Elemental(SpellPreparation):
    def __init__(self, caster: wizard.Wizard, element: str) -> None:
        super().__init__(caster)
        self.element = element
        self._required_states: list[wizard.SpellCastingState] = [
            wizard.FormPending(self.caster, self),
        ]

    def assign_form(self, form: Form) -> None:
        super().assign_form(form)
        if form in (Form.BALL, Form.RAY):
            self._required_states.append(wizard.DirectionPending(self.caster, self))

    def next_state(self) -> wizard.SpellCastingState | None:
        if self._required_states:
            return self._required_states.pop(0)
        else:
            return None

    def effect(self, game_state: state.GameState) -> None:
        origin = self.caster.position
        spell_object: objects.SpellObject
        match self.form:
            case Form.BALL:
                spell_object = objects.Projectile(origin, self.direction, self.element)
            case Form.RAY:
                spell_object = objects.Ray(origin, self.direction, self.element)
            case Form.NOVA:
                spell_object = objects.Nova(origin, self.element)

        game_state.tangible_spells.append(spell_object)
