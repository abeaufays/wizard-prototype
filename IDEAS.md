# Gameplay ideas

Questions to revisit as we play. See README.md for current controls and GLOSSARY.md for agreed vocabulary.

## Relative directions and Pull

Push a projectile towards an enemy or move an enemy one tile away from a summon.
The same action could feel like a pull when the reference is the caster.

Would Pull need its own spell if Push accepted “towards” and “away from”?
Which direction wins when the reference is diagonally opposite the target?

## Variable speed and simulation steps

A fast projectile could cross several tiles in one turn, checking for collisions at each step.
Slower projectiles would leave more opportunities to redirect them.

Can two projectiles collide while crossing paths?
Which steps should the player see before acting again?

## Action counts

What should `3blf` mean to someone playing for the first time?
Three fireballs, one stronger fireball, or one faster fireball?

Repetition fits Vim's grammar and leaves power and speed available as separate parameters.
Would three fireballs launch together or over three turns?

## Combining elements

Fire and air could produce a different spell together than either produces alone.
Would reversing their order change the result?

The first element currently completes a cast.
How could a player signal a combination while keeping single-element casts immediate?

## Consequences for blunders

How should a mistyped command, an unavailable action and an impossible
selection affect play? Would losing a turn alone make mistakes matter?
Consider how players can learn the grammar without exhausting their life.

## Action history

Would a short log help players learn from recent blunders?
Repeating a command raises a different question. Should repeating Push
select the newest projectile again or keep the original target?

## Mana and unlocks

Unlocking a selector could give the player new ways to use several familiar spells at once.
For example, selecting the newest summon could help aim both Teleport and Nova.

Should mana pay for the effect, the precision of the selection, or both?

## Chaining motions

Teleporting diagonally can reward spotting a tree directly below the desired tile.
Allowing two consecutive motions would let the player reach it without the tree.

Would an expensive or late-game unlock preserve the incentive to read the terrain?

## Terrain as a reference

A river could guide a Teleport even though it spans many tiles.
Which tile should count as the reference for “three tiles east of the river”?

Could freezing part of the river create a new landmark to aim from?

## Effects unique to an element and form

An ice ray could freeze a path across water while an ice ball creates an obstacle on impact.
That gives the player a reason to choose a form beyond the shape of the affected area.

Which combinations reward experimentation while keeping unfamiliar spells predictable?
