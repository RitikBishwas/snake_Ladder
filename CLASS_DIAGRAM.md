# Class Diagram

```mermaid
classDiagram
    class Game {
        - Board board
        - List~Player~ players
        - Dice dice
        - int moves_total
        - dict moves_by_player
        + turn_order() Iterable~Player~
        + take_turn(player) str
        + play_until_win() Player
    }

    class Board {
        - int size
        - List~Snake~ snakes
        - List~Ladder~ ladders
        - dict snake_starts
        - dict ladder_starts
        + get_transition(position) int
        + is_winning(position) bool
    }

    class Dice {
        - int sides
        - Generator _rng
        + roll() int
        + rolls(n) generator
        + __iter__() generator
    }

    class Player {
        + str name
        + int position
    }

    class Snake {
        + int start
        + int end
    }

    class Ladder {
        + int start
        + int end
    }

    class ConfigLoader {
        + load_config(path) Tuple
        + _build_entities(items) Tuple
    }

    Game --> Board : uses
    Game --> Dice : uses
    Game --> Player : manages
    Board --> Snake : contains
    Board --> Ladder : contains
    ConfigLoader --> Snake : creates
    ConfigLoader --> Ladder : creates
```

## Class Responsibilities

| Class | Responsibility |
|-------|---------------|
| **Game** | Orchestrates gameplay, manages turn order (generator), tracks moves, determines winner |
| **Board** | Holds board size, snakes, ladders; resolves transitions; checks win condition |
| **Dice** | Generates random rolls using NumPy RNG; supports generator/iterator patterns |
| **Player** | Stores player name and current position on the board |
| **Snake** | Immutable dataclass representing a snake (start → end, going down) |
| **Ladder** | Immutable dataclass representing a ladder (start → end, going up) |
| **ConfigLoader** | Loads configuration from JSON/CSV files using map/filter/reduce |

## Interactions

1. **Player → Board**: When a player moves, `Game` calls `Board.get_transition()` to check for snakes/ladders
2. **Game → Dice**: `Game.take_turn()` calls `Dice.roll()` to get the dice value
3. **ConfigLoader → Board**: Configuration is loaded and passed to `Board` constructor
4. **Game → Player**: `Game` updates `Player.position` after each move
