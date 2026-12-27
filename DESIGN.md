# Designing the spellcasting playground

The fun we want is spotting a possibility in the world, expressing it in a few
keystrokes and seeing it happen. A player who learns one new selector should
discover new uses for spells they already know.

README.md lists playable commands. GLOSSARY.md defines the vocabulary.
The examples below also explore how future mechanics should fit together.
IDEAS.md keeps track of open questions.

## Borrow Vim's grammar

Vim lets you combine a familiar operator with a newly learned motion or text
object. Our equivalent of a text object is something meaningful in the world,
like the second newest projectile. The player can name it without tracing a
path to it with a cursor.

Start with the action so the player can see which choices are valid next.
Finish as soon as the command is unambiguous. In `nf` and `n5lf`, the final
element lets Nova accept an optional destination without a timeout or Enter.
Teleport needs no element, so `t5l` completes on the direction.

Keep counts local to the choice they qualify. In `t5l`, five is a distance.
In `p2nk`, two is a rank. The player pushes one projectile upwards.

## Let the action interpret the selection

For elemental spells, the form determines which tiles are affected and the
element determines what happens there. Teleport shows why other spells need
their own parameters.

- A ball or ray needs a direction. Requiring an endpoint would make players
  specify a range just to fire down a corridor and introduce ambiguous paths
  for targets off the caster's row or column.
- Nova needs a center. Imagine selecting an enemy. Its position at cast time
  fixes the center even if it moves. The expanding ring may never hit it.
- Push needs the projectile itself. Changing its direction preserves its
  identity, original caster and remaining lifetime.

Eligibility belongs to each parameter. Imagine teleporting an ally to a
landmark. The ally must be movable, while the landmark only needs to supply
a valid destination.

Apply eligibility and any optional category filter before ranking or assigning
labels. If the newest projectile has no movement left, the next one becomes
the newest eligible choice. Labels and rankings should agree on that pool.

## Make the environment useful

Consider a future Teleport destination six tiles right and three tiles up.
If two motions could be chained freely, the player could reach it from
anywhere with the right counts. With a single motion, spotting a tree three
tiles below the destination becomes a tactical advantage.

The intended composition is to select the tree by label, then use it as the
reference for a motion. A label identifies the tree. The motion supplies the
relationship. The tree could equally come from another selector, such as
“nearest tree to my oldest summon”.

Keep that distinction when adding selectors. A thing in the world can anchor
a motion. A tile produced by a previous motion cannot.

## Separate preparation from execution

The player controls a wizard. The wizard owns the choices made so far.
After `p2n`, the display should be able to show the selected projectile
and the missing direction without replaying keys. Keep the Vim grammar
close to preparation and avoid duplicating it in a second command language.

Preparation resolves selections. After `p2nk`, Push carries the selected
projectile and the direction up. If that projectile expires before execution,
the action fails. Repeating the selection could push a different projectile.

A test or an enemy wizard can supply a complete action directly. Check world
conditions at execution so every caller follows the same rules, even when
it skips interactive preparation.

## Preserve the rhythm of play

Movement uses the same execution rules as spells and completes immediately.
Other actions can take several keystrokes.
A wizard prepares one action at a time. The display can show partial commands
and temporary labels while the world stays unchanged, so cancellation needs no undo.

Actions apply their own effects. The game uses the outcome to advance time
and apply any blunder penalty exactly once. Completion spends one turn. Invalid input
during preparation and failed actions currently cost one life and one turn each.
Keep the latest outcome and the specific reason for a blunder available
for feedback. The display should not need to reconstruct the mistake from keys.
An unavailable action costs nothing today. Pressing `p` with no eligible
projectile should still give visible feedback. Explain the mistake independently
of whether it carries a penalty.

If we introduce mana, calculate the cost as the wizard makes choices during
preparation. Two different selectors can resolve to the same target.

A faster projectile might eventually cross several tiles in one turn.
Simulation steps could resolve collisions along the way without giving the
player another action. Rendering those steps must never change the outcome.

## Learn from play before balancing

First test whether a mechanic creates interesting choices with existing
commands. If aiming farther made a projectile faster, players might always
aim past their target. Explore that incentive before trying to fix it with
mana costs. Leave progression and unlocks for later playtests.
