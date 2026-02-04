from __future__ import annotations

from numpy.random import default_rng


class Dice:
    def __init__(self, sides: int = 6, seed: int | None = None):
        if sides < 2:
            raise ValueError("Dice must have at least 2 sides")
        self.sides = sides
        self._rng = default_rng(seed)

    def roll(self) -> int:
        # Returns an int in [1, sides]
        return int(self._rng.integers(1, self.sides + 1))

    def rolls(self, n: int):
        """Generator yielding n dice rolls."""
        for _ in range(n):
            yield self.roll()

    def __iter__(self):
        """Infinite generator of dice rolls."""
        while True:
            yield self.roll()