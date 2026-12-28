from wizard_prototype.game.outcome import Kind, Outcome
from wizard_prototype import utils
from wizard_prototype.game.spells.objects import ActiveSpell, Projectile


class Push:
    def __init__(self, spells: list[ActiveSpell]) -> None:
        self.candidates = [
            spell for spell in reversed(spells)
            if isinstance(spell, Projectile) and spell.age < spell.lifetime
        ]
        self.rank: int | None = None
        self.target: Projectile | None = None
        self.labels: dict[str, Projectile] = {}

    def select(self, cmd: str, origin: utils.Vec2D) -> Outcome:
        if self.labels:
            self.target = self.labels.get(cmd)
            if self.target is None:
                return Outcome(Kind.INVALID_INPUT, "Expected a visible label")
            self.labels.clear()
            return Outcome(Kind.PREPARING)
        if cmd == "s" and self.rank is None:
            # One label per tile, with the newest projectile on top.
            visible = {}
            for projectile in self.candidates:
                visible.setdefault(projectile.position, projectile)
            # At most one projectile per turn, each lasting ten turns.
            self.labels = dict(zip("asdfghjklz", visible.values()))
            return Outcome(Kind.PREPARING)
        if cmd.isascii() and cmd.isdigit():
            rank = (self.rank or 0) * 10 + int(cmd)
            if rank == 0:
                return Outcome(Kind.INVALID_INPUT, "Rank must be positive")
            self.rank = rank
            return Outcome(Kind.PREPARING)

        candidates = self.candidates
        rank = self.rank or 1
        if cmd not in ("n", "o", "c"):
            return Outcome(Kind.INVALID_INPUT, "Expected a projectile selector")
        if rank > len(candidates):
            return Outcome(
                Kind.FAILED_ACTION, "Rank exceeds the number of eligible projectiles"
            )
        match cmd:
            case "n":
                self.target = candidates[rank - 1]
            case "o":
                self.target = candidates[-rank]
            case "c":
                def distance(spell: Projectile) -> int:
                    row, column = utils.sub(spell.position, origin)
                    return abs(row) + abs(column)

                self.target = sorted(candidates, key=distance)[rank - 1]
        return Outcome(Kind.PREPARING)
