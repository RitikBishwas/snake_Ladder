from __future__ import annotations

from functools import reduce
from typing import List, Iterable

from .board import Board
from .dice import Dice
from .entities import Player
from .utils import log_move


class Game:
    def __init__(self, board: Board, players: List[Player], dice: Dice):
        if len(players) < 2:
            raise ValueError("Game requires at least two players")
        self.board = board
        self.players = players
        self.dice = dice
        self.moves_total: int = 0
        self.moves_by_player: dict[str, int] = {p.name: 0 for p in players}

    def turn_order(self) -> Iterable[Player]:
        """Generator cycling players in order indefinitely."""
        idx = 0
        while True:
            yield self.players[idx]
            idx = (idx + 1) % len(self.players)

    def _resolve_position(self, pos: int) -> int:
        """Follow chained snakes/ladders until stable. Uses reduce over a generator."""

        def transitions():
            current = pos
            while True:
                new = self.board.get_transition(current)
                if new == current:
                    # yield final state as well so reduce can pick it
                    yield current
                    break
                else:
                    yield new
                    current = new

        # Reduce to the last yielded value (final resolved position)
        return reduce(lambda _, x: x, transitions(), pos)

    @log_move
    def take_turn(self, player: Player) -> str:
        roll = self.dice.roll()
        tentative = player.position + roll
        if tentative > self.board.size:
            # Require exact landing on final square
            return f"{player.name} rolled {roll} but needs exact {self.board.size - player.position}. Stays at {player.position}."
        player.position = self._resolve_position(tentative)
        msg = f"{player.name} rolled {roll} -> moves to {tentative}"
        # Check if landed on snake/ladder
        if player.position != tentative:
            if player.position > tentative:
                msg += f"\nEvent: Ladder up! to {player.position}"
            else:
                msg += f"\nEvent: Snake bite! to {player.position}"
        # Update move counters
        self.moves_total += 1
        self.moves_by_player[player.name] += 1
        return msg

    def play_until_win(self) -> Player:
        for p in self.turn_order():
            self.take_turn(p)
            if self.board.is_winning(p.position):
                print(f"🏁 {p.name} wins at {p.position}!")
                return p