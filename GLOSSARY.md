# Spellcasting

A wizard prepares and casts spells to affect the world.

## Language

**Action**:
What a wizard chooses to do, such as pushing a projectile. A complete action has a resolved value for every required **Action parameter**.

**Action preparation**:
The choices a wizard makes for one unfinished **Action**. A wizard can prepare one action at a time.

**Outcome**:
The result of handling one input, including the reason for any **Blunder**.
The game keeps only the latest outcome and uses it to apply turn and life costs.

**Blunder**:
An instance of **Invalid input**, an **Unavailable action** or a **Failed action**. Cancelling preparation and pressing an unrecognized key while idle are not blunders.

**Invalid input**:
A command that does not fit the current **Action preparation**, such as a distance where a direction is required.

**Unavailable action**:
An **Action** a wizard cannot begin preparing, such as **Push** when no projectile has movement remaining.

**Failed action**:
An **Action** that cannot proceed despite valid input, such as selecting the ninth newest projectile when only two are eligible.

**Action parameter**:
A detail that specifies how to perform an **Action**, such as the projectile to push or its new **Direction**.

**Caster**:
The wizard who originally cast a spell.

**Turn**:
One opportunity for a wizard to act. A turn can contain multiple **Simulation steps**.

**Simulation step**:
An interval within a **Turn** in which movement and collisions are resolved without another player decision.

**Element**:
The magical property that determines what happens to those affected by an **Elemental spell**. Fire, air and ice are elements.

**Form**:
The shape that determines which tiles an **Elemental spell** affects. Ball, ray and nova are forms.

**Elemental spell**:
A spell that combines an **Element** and a **Form**.

**Spell preparation**:
The process of choosing the details of a spell before casting it, such as the direction of a ray.

**Active spell**:
A spell that has been released and is still present in the world.
_Avoid_: Tangible spell, spell object

**Selection**:
The place or thing a wizard chooses for an **Action**.

**Target**:
The place or thing an **Action** acts on, such as the projectile being pushed.

**Direction**:
An orientation without a distance or endpoint. Balls and rays are aimed in a direction.

**Destination**:
A specific tile chosen for an **Action**, such as the landing tile for **Teleport** or the center of a nova. Selecting an enemy for a nova fixes its center at the enemy's position at cast time.

**Motion**:
A **Relative selector** that identifies a tile by a single **Direction** and an optional distance from a **Reference**. The reference must be something present in the world, such as the **Caster**, a landmark or an **Active spell**. A tile selected by another motion cannot serve as that reference.

**Teleport**:
A spell that moves the **Caster** directly to a **Destination** in one **Turn**.

**Push**:
An **Action** that sends a **Target** in a chosen **Direction**. A pushed projectile follows that direction for its remaining travel, keeping its original **Caster** and lifetime.

**Selector**:
A way to make one **Selection**, such as a **Motion** or a search for the nearest enemy.

**Reference**:
The place or thing from which a relationship is evaluated. A landmark chosen with a **Label selector** can serve as the starting point of a **Motion**.

**Relative selector**:
A **Selector** that makes a **Selection** in relation to a **Reference**, such as the enemy nearest a landmark. Its result can serve as a **Reference** for another relative selector if it meets that selector's requirements.

**Candidate**:
A thing in the world that a wizard might select, such as an enemy or a projectile.

**Eligibility**:
Whether a **Candidate** is valid for a particular **Action parameter**. A projectile is eligible for **Push** only while it has movement remaining.

**Category filter**:
An optional restriction to a group of **Candidates**, such as enemies or active spells. Without a filter, all candidates eligible for the **Action parameter** are considered.

**Label selector**:
A **Selector** that lets a wizard choose one eligible **Candidate** by typing its temporary label. Only candidates matching the optional **Category filter** receive labels.
_Avoid_: Hop

**Ordering**:
The rule for ranking eligible **Candidates** that match the optional **Category filter**, such as nearest first or newest first.

**Rank**:
The position of an eligible candidate in an **Ordering**, starting at one. The second newest **Active spell** is the second most recently cast spell still active.
