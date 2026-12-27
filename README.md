# Wizard prototype

## Backstory
Motions and Operators in Vim reminded me a bit of Magicka, and I thought it would make a nice wizard / spell casting game, so I decided to make one.

## Requirements
- A UTF-8 terminal with emoji support
- Python

## How to run
```uv run wizard-prototype```

## General Ideas
You can move your wizard with `hjkl`   
Cast a spell by selecting an element and a form. Balls and rays also need a direction.

You can use `Space` to cancel a spell mid-cast  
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

## Current State
There is nothing expect casting spells (the fun is in making it more than playing)
