from __future__ import annotations

import argparse
from typing import List
import os

from snake_ladder.board import Board
from snake_ladder.config_loader import load_config
from snake_ladder.dice import Dice
from snake_ladder.entities import Player
from snake_ladder.game import Game
from snake_ladder.utils import handle_errors


def _parse_players(arg: str | None, force_count_prompt: bool = False) -> List[Player]:
    if arg and not force_count_prompt:
        names = [x.strip() for x in arg.split(",") if x.strip()]
        return [Player(name=n) for n in names]
    # Interactive: ask for number of players and names individually
    try:
        count_raw = input("Enter number of players (>=2) [default 2]: ").strip()
        count = int(count_raw) if count_raw else 2
        if count < 2:
            print("Minimum 2 players required. Using 2.")
            count = 2
    except ValueError:
        print("Invalid number. Using 2 players.")
        count = 2
    players: List[Player] = []
    for i in range(count):
        name = input(f"Enter name for Player {i+1} [default {'Alice' if i==0 else 'Bob'}]: ").strip()
        if not name:
            name = "Alice" if i == 0 else ("Bob" if i == 1 else f"Player{i+1}")
        players.append(Player(name=name))
    return players


@handle_errors
def main():
    parser = argparse.ArgumentParser(description="Console Snake & Ladder Game")
    parser.add_argument("--config", default="configs/sample_config.json", help="Path to JSON or CSV config")
    parser.add_argument("--players", default=None, help="Comma-separated player names")
    parser.add_argument("--interactive", action="store_true", help="Play turn-by-turn interactively")
    parser.add_argument("--clear", action="store_true", help="Clear screen each turn for a cleaner UI")
    parser.add_argument("--config-choice", action="store_true", help="Prompt to choose sample config (JSON or CSV)")
    args = parser.parse_args()

    cfg_path = args.config
    # In interactive mode, always offer a simple choice between JSON and CSV
    if args.interactive or args.config_choice:
        print("Choose configuration file:")
        print("  [1] JSON  (configs/sample_config.json)")
        print("  [2] CSV   (configs/sample_config.csv)")
        choice = input("Select option 1 or 2 [default 1]: ").strip()
        if choice == "2":
            cfg_path = "configs/sample_config.csv"
        else:
            cfg_path = "configs/sample_config.json"

    board_size, snakes, ladders, extras = load_config(cfg_path)
    board = Board(board_size, snakes=snakes, ladders=ladders)
    dice_sides = int(extras.get("dice_sides", 6))
    seed = extras.get("seed")
    dice = Dice(sides=dice_sides, seed=seed)

    # If interactive, force count+name prompts; otherwise use --players or fallback
    players = _parse_players(args.players, force_count_prompt=args.interactive)
    game = Game(board=board, players=players, dice=dice)

    print(f"Starting game with board size {board.size} and players: {', '.join(p.name for p in players)}")
    print(f"Using config: {cfg_path}")
    if snakes or ladders:
        ladders_str = ", ".join(f"{l.start}->{l.end}" for l in ladders) or "None"
        snakes_str = ", ".join(f"{s.start}->{s.end}" for s in snakes) or "None"
        print("Board items:")
        print(f"  Ladders: {ladders_str}")
        print(f"  Snakes : {snakes_str}")

    def _print_positions():
        names = [p.name for p in players]
        name_w = max(len(n) for n in names)
        pos_w = max(len(str(p.position)) for p in players + [Player("_", position=board.size)])
        mv_w = max(len(str(game.moves_by_player.get(p.name, 0))) for p in players)
        header = f"{'Name'.ljust(name_w)} | {'Pos'.rjust(pos_w)} | {'Moves'.rjust(mv_w)}"
        sep = "-" * len(header)
        print(sep)
        print(header)
        print(sep)
        for p in players:
            print(f"{p.name.ljust(name_w)} | {str(p.position).rjust(pos_w)} | {str(game.moves_by_player.get(p.name, 0)).rjust(mv_w)}")
        print(sep)
        # Total moves suppressed per user request

    if args.interactive:
        turn_gen = game.turn_order()
        while True:
            if args.clear:
                os.system("cls")
            current = next(turn_gen)
            print("=" * 50)
            print(f"Turn {game.moves_total + 1}: {current.name} to roll")
            print("=" * 50)
            _print_positions()
            user_in = input("Press Enter to roll, or type 'q' to quit: ").strip().lower()
            if user_in == "q":
                print("Quitting game.")
                break
            game.take_turn(current)
            _print_positions()
            if board.is_winning(current.position):
                print(f"Winner: {current.name}")
                break
    else:
        winner = game.play_until_win()
        print(f"Winner: {winner.name}")


if __name__ == "__main__":
    main()