# Wizard prototype

## Backstory
Motions and Operators in Vim reminded me a bit of Magicka, and I thought it would make a nice wizard / spell casting game, so I decided to make one.

## Requirements
- A UTF-8 terminal with emoji support
- Python

## How to run
```uv run wizard-prototype```

## General Ideas
Move one tile with `hjkl`.
Teleport with `t`, an optional positive distance and a direction.
`t5l` moves five tiles right in one turn. `tk` moves one tile up.
The direction completes Teleport immediately.

Choose a form first. The final element casts the spell and advances one turn.

- `blf` casts a fireball to the right.
- `rki` casts an ice ray upwards.
- `nf` casts a fire nova centered on you.
- `n5lf` centers it five tiles right. Use one direction with an optional positive distance (`nlf` means `n1lf`). Balls and rays take only a direction.

Press `Space` to cancel without spending a turn. An invalid choice mid-cast costs one life and one turn.
`q` will quit the game  

### Elements
- `f`: Fire
- `a`: Air
- `i`: Ice

### Forms
- `b`: Ball
- `r`: Ray
- `n`: Nova (an expanding ring that lasts two turns)

### Directions
- `h`: Left
- `j`: Down
- `k`: Up
- `l`: Right

### Redirect

Press `d`, optionally enter a positive rank, choose `n` (newest), `o` (oldest)
or `c` (closest), then enter a direction. For example, `d2nk` turns the
second newest projectile upwards. Closest counts horizontal and vertical
steps, with newer projectiles winning ties.

Alternatively press `ds` to show temporary labels. Type a displayed letter,
then a direction. For example, `dsak` redirects the projectile labelled
`a` upwards. Overlapping projectiles share a tile, so only the newest gets
a label. Use rank to reach the others.

Only projectiles with movement remaining qualify. With none, `d` does nothing.
Choosing is free. The final direction spends one turn and moves the projectile
without resetting its lifetime. Space cancels. Invalid choices cost one life and one turn.
