from wizard_prototype import utils
from wizard_prototype.game.spells.objects import ActiveSpell, Projectile


class Redirect:
    def __init__(self, spells: list[ActiveSpell]) -> None:
        self.candidates = [
            spell for spell in reversed(spells)
            if isinstance(spell, Projectile) and spell.age < spell.lifetime
        ]
        self.rank: int | None = None
        self.target: Projectile | None = None
        self.labels: dict[str, Projectile] = {}

    def select(self, cmd: str, origin: utils.Vec2D) -> bool:
        if self.labels:
            self.target = self.labels.get(cmd)
            self.labels.clear()
            return self.target is not None
        if cmd == "s" and self.rank is None:
            # One label per tile, with the newest projectile on top.
            visible = {}
            for projectile in self.candidates:
                visible.setdefault(projectile.position, projectile)
            # At most one projectile per turn, each lasting ten turns.
            self.labels = dict(zip("asdfghjklz", visible.values()))
            return True
        if cmd.isascii() and cmd.isdigit():
            rank = (self.rank or 0) * 10 + int(cmd)
            if rank == 0:
                return False
            self.rank = rank
            return True

        candidates = self.candidates
        rank = self.rank or 1
        if rank > len(candidates):
            return False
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
            case _:
                return False
        return True
