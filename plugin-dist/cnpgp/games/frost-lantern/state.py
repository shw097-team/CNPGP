"""Frost Lantern: a third original game-neutral holdout fixture.

Pure standard-library deterministic grid puzzle used to prove that another
unrelated game can bind to the generic CNPGP evidence/checkpoint contracts.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


WIDTH = 6
HEIGHT = 4
START = (0, 0)
LANTERN = (2, 1)
EXIT = (5, 3)
WALLS = frozenset({(1, 1), (3, 2), (4, 0)})
MOVES = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


@dataclass
class FrostLantern:
    seed: int = 1
    player: tuple[int, int] = START
    has_lantern: bool = False
    steps_left: int = 16
    status: str = "PLAYING"
    history: tuple[str, ...] = ()

    @classmethod
    def new(cls, seed: int = 1) -> "FrostLantern":
        return cls(seed=int(seed), steps_left=14 + int(seed) % 3)

    def step(self, action: str) -> bool:
        if self.status != "PLAYING":
            return False
        action = action.upper()
        if action not in MOVES:
            return False
        dx, dy = MOVES[action]
        nx, ny = self.player[0] + dx, self.player[1] + dy
        self.steps_left -= 1
        self.history = self.history + (action,)
        if 0 <= nx < WIDTH and 0 <= ny < HEIGHT and (nx, ny) not in WALLS:
            self.player = (nx, ny)
        if self.player == LANTERN:
            self.has_lantern = True
        if self.has_lantern and self.player == EXIT:
            self.status = "WON"
        elif self.steps_left <= 0:
            self.status = "LOST"
        return True

    def snapshot(self) -> dict[str, Any]:
        return {
            "game": "frost-lantern",
            "seed": self.seed,
            "player": list(self.player),
            "has_lantern": self.has_lantern,
            "steps_left": self.steps_left,
            "status": self.status,
            "history": list(self.history),
        }


def solve(seed: int = 1) -> list[str]:
    """Breadth-first solver for the original holdout fixture."""
    from collections import deque

    start = FrostLantern.new(seed)
    queue = deque([(start, [])])
    seen = {(start.player, start.has_lantern)}
    while queue:
        state, path = queue.popleft()
        if state.status == "WON":
            return path
        for action in ("R", "D", "U", "L"):
            nxt = FrostLantern(
                seed=state.seed,
                player=state.player,
                has_lantern=state.has_lantern,
                steps_left=state.steps_left,
                status=state.status,
                history=state.history,
            )
            if not nxt.step(action):
                continue
            key = (nxt.player, nxt.has_lantern)
            if nxt.status != "LOST" and key not in seen:
                seen.add(key)
                queue.append((nxt, path + [action]))
    return []
