# Sample Game Walkthrough

Config: [configs/sample_config.json](configs/sample_config.json)
Players: Alice, Bob
Dice: 6 sides, seed=42

```
Starting game with board size 100 and players: Alice, Bob
Alice rolled 6 -> moves to 6
Bob rolled 1 -> moves to 1
Alice rolled 1 -> moves to 7
Bob rolled 6 -> moves to 7
Alice rolled 3 -> moves to 10
Bob rolled 1 -> moves to 8
Alice rolled 2 -> moves to 12 -> ladder to 26
Bob rolled 6 -> moves to 14
...
🏁 Alice wins at 100!
Winner: Alice
```

This sample demonstrates ladders and snakes being applied. Actual turns vary with dice rolls; set `seed` in the JSON config for reproducibility.