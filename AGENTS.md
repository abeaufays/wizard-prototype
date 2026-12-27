# Wizard prototype

## Project vision

Build a keyboard-driven spellcasting playground inspired by Vim.
Reward players for combining simple commands and noticing opportunities in the world.
Keep balance, mana and progression out of scope until explicitly requested.

## Domain modeling

- Read DESIGN.md for the reasoning behind gameplay constraints. Update it when those decisions change.
- Read GLOSSARY.md before introducing or changing domain concepts.
- Use the same terms in code and documentation. Update the glossary as decisions settle.
- Discuss unresolved gameplay rules before implementing them.
- Record promising ideas and open questions in IDEAS.md.

## Design principles

- Reuse selectors and action parameters across compatible spells.
- Preserve constraints that reward creativity. For example, a landmark can anchor a motion, but another motion cannot.
- Keep key handling, game rules and terminal rendering separate.
- Distinguish player turns from simulation steps. Rendering should never advance the game.
- Introduce abstractions when concrete gameplay needs them.

## Development

- Run the game with `uv run wizard-prototype` in a UTF-8 terminal with emoji support.
- Keep README.md in sync with playable controls.
- Cover gameplay changes with automated tests. Check turn costs and cancellation when changing input handling.
- Run the suite with `uv run python -m unittest discover -s tests`.

## Agent skills

### Issue tracker

Use GitHub Issues. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the five default triage labels. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context repository. See `docs/agents/domain.md`.
