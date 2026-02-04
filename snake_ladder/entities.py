from dataclasses import dataclass


@dataclass(frozen=True)
class Snake:
    start: int
    end: int

    def __post_init__(self):
        if self.end >= self.start:
            raise ValueError("Snake must go down: end < start")


@dataclass(frozen=True)
class Ladder:
    start: int
    end: int

    def __post_init__(self):
        if self.end <= self.start:
            raise ValueError("Ladder must go up: end > start")


@dataclass
class Player:
    name: str
    position: int = 0