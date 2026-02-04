from __future__ import annotations

from typing import List, Optional

from .entities import Snake, Ladder


class Board:
    def __init__(self, size: int, snakes: Optional[List[Snake]] = None, ladders: Optional[List[Ladder]] = None):
        if size <= 0:
            raise ValueError("Board size must be positive")
        self.size = size
        self.snakes = snakes or []
        self.ladders = ladders or []
        self._validate()

        # Quick lookup maps
        self.snake_starts = {s.start: s.end for s in self.snakes}
        self.ladder_starts = {l.start: l.end for l in self.ladders}

    def _validate(self) -> None:
        # Ensure positions within board and no overlap of starts
        starts = set()
        for s in self.snakes:
            if not (1 <= s.end < s.start <= self.size):
                raise ValueError("Snake positions must be within board and go down")
            if s.start in starts:
                raise ValueError("Duplicate start position in snakes/ladders")
            starts.add(s.start)
        for l in self.ladders:
            if not (1 <= l.start < l.end <= self.size):
                raise ValueError("Ladder positions must be within board and go up")
            if l.start in starts:
                raise ValueError("Duplicate start position in snakes/ladders")
            starts.add(l.start)

    def get_transition(self, position: int) -> int:
        """Return new position if on a snake or ladder start, else same position."""
        if position in self.snake_starts:
            return self.snake_starts[position]
        if position in self.ladder_starts:
            return self.ladder_starts[position]
        return position

    def is_winning(self, position: int) -> bool:
        return position == self.size