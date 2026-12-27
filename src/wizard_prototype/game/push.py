from wizard_prototype import utils
from wizard_prototype.game.outcome import Outcome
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

    def select(self, cmd: str, origin: utils.Vec2D) -> Outcome | None:
        if self.labels:
            self.target = self.labels.get(cmd)
            self.labels.clear()
            if self.target is None:
                return Outcome("invalid input", "Unknown projectile label")
            return None
        if cmd == "s" and self.rank is None:
            # One label per tile, with the newest projectile on top.
            visible = {}
            for projectile in self.candidates:
                visible.setdefault(projectile.position, projectile)
            # At most one projectile per turn, each lasting ten turns.
            self.labels = dict(zip("asdfghjklz", visible.values()))
            return None
        if cmd.isascii() and cmd.isdigit():
            rank = (self.rank or 0) * 10 + int(cmd)
            if rank == 0:
                return Outcome("invalid input", "Rank must be positive")
            self.rank = rank
            return None

        candidates = self.candidates
        rank = self.rank or 1
        match cmd:
            case "n":
                index = rank - 1
            case "o":
                index = -rank
            case "c":
                def distance(spell: Projectile) -> int:
                    row, column = utils.sub(spell.position, origin)
                    return abs(row) + abs(column)

                candidates = sorted(candidates, key=distance)
                index = rank - 1
            case _:
                return Outcome("invalid input", "Invalid projectile selector")

        if rank > len(candidates):
            return Outcome("failed action", "Projectile rank out of range")
        self.target = candidates[index]
        return None
