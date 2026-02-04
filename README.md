# Snake & Ladder (Console)

A console-based Snake and Ladder game implemented in Python with clean, modular OO design. Configuration is external (JSON/CSV). Runnable locally and via Docker.

## Features
- Configurable board size and items (snakes/ladders)
- Clean class design: `Game`, `Board`, `Snake`, `Ladder`, `Player`, `Dice`
- Demonstrates decorators, generators/iterators, map/filter/reduce, file & exception handling
- JSON and CSV configuration loaders
- Dockerized for easy running

## Quick Start (Local)

### 1) Create and activate a virtual environment (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies
```powershell
python -m pip install -r requirements.txt
```

### 3) Run the game
```powershell
python main.py --config configs/sample_config.json --players "Alice,Bob"
```

- Omit `--players` to be prompted.
- Use `configs/sample_config.csv` as an alternative config.

### Interactive mode
Run turn-by-turn with prompts:
```powershell
python main.py --interactive --config configs/sample_config.json
```
Press Enter on each turn to roll, or `q` to quit.

### Choose JSON vs CSV interactively
In interactive mode, you'll be prompted to choose:
```powershell
python main.py --interactive
```
You can also trigger the prompt without interactive mode:
```powershell
python main.py --config-choice
```
Or pass a path explicitly:
```powershell
python main.py --interactive --config configs/sample_config.csv
```

## Docker

### Build
```powershell
docker build -t snake-ladder .
```

### Run (interactive)
```powershell
docker run -it snake-ladder
```

## Configuration Format

### JSON (recommended)
`configs/sample_config.json`:
- `board_size`: final square (e.g., 100)
- `items`: list of objects `{ type: 'snake'|'ladder', start: int, end: int }`
- optional: `dice_sides`, `seed`

### CSV
`configs/sample_config.csv`:
- Row with `type=config` and `start` set to `board_size`
- Subsequent rows: `type` in {`snake`,`ladder`}, `start`, `end`

## Rules
- Two or more players
- Players take turns rolling a die
- Move forward by roll
- If landing on a snake: go down; ladder: go up
- Exact landing on the final square is required to win

## Architecture Notes
- `Dice` uses NumPy RNG and supports generators (`rolls(n)`, infinite iterator).
- `Game.turn_order()` is a player generator.
- Position resolution chains snakes/ladders and uses `reduce` to compute the final square.
- `@log_move` decorator prints each move; `@handle_errors` wraps main for graceful errors.
- `config_loader` demonstrates `try/except/else/finally`, plus `map/filter/reduce` creating entities.

## Class Diagram
See [CLASS_DIAGRAM.md](CLASS_DIAGRAM.md).

## Sample Walkthrough
See [WALKTHROUGH.md](WALKTHROUGH.md).