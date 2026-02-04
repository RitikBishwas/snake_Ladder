from __future__ import annotations

import json
import os
from functools import reduce
from typing import Tuple, List, Dict

import pandas as pd

from .entities import Snake, Ladder
from .utils import ConfigError


def _build_entities(items: List[Dict]) -> Tuple[List[Snake], List[Ladder]]:
    # Use map to create objects; filter invalid rows defensively
    def to_snake(d):
        return Snake(int(d["start"]), int(d["end"]))

    def to_ladder(d):
        return Ladder(int(d["start"]), int(d["end"]))

    snakes = list(map(to_snake, filter(lambda x: x.get("type") == "snake", items)))
    ladders = list(map(to_ladder, filter(lambda x: x.get("type") == "ladder", items)))

    # Use reduce to compute a simple stat (net movement impact), not used in logic but demonstrates usage
    _ = reduce(lambda acc, s: acc + (s.end - s.start), snakes, 0) + \
        reduce(lambda acc, l: acc + (l.end - l.start), ladders, 0)
    # (stat value discarded; it's illustrative)

    return snakes, ladders


def load_config(path: str) -> Tuple[int, List[Snake], List[Ladder], Dict]:
    """
    Load board size and snake/ladder positions from a JSON or CSV file.
    Returns (board_size, snakes, ladders, extras)
    """
    if not os.path.exists(path):
        raise FileNotFoundError(path)

    ext = os.path.splitext(path)[1].lower()
    board_size: int
    extras: Dict = {}
    try:
        if ext == ".json":
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if not isinstance(data, dict):
                raise ConfigError("JSON must be an object")
            board_size = int(data.get("board_size", 100))
            items = data.get("items", [])
            extras = {k: v for k, v in data.items() if k not in {"board_size", "items"}}
        elif ext == ".csv":
            df = pd.read_csv(path)
            # Expect either a 'board_size' column value or a special config row
            if "board_size" in df.columns:
                bs_series = df["board_size"].replace("", pd.NA).dropna()
                if len(bs_series) > 0:
                    board_size = int(bs_series.iloc[0])
                    items_df = df.drop(columns=["board_size"]).dropna(subset=["type", "start", "end"], how="any")
                else:
                    # Fallback: detect a config row where type == 'config' and start holds board_size
                    cfg_rows = df[df.get("type", pd.Series(dtype=str)) == "config"]
                    if cfg_rows.empty:
                        raise ConfigError("CSV must include a board_size value or a config row")
                    board_size = int(cfg_rows["start"].iloc[0])
                    items_df = df[df.get("type", pd.Series(dtype=str)).isin(["snake", "ladder"])]
            else:
                # No board_size column at all: require a config row
                cfg_rows = df[df.get("type", pd.Series(dtype=str)) == "config"]
                if cfg_rows.empty:
                    raise ConfigError("CSV must include board_size column or a config row")
                board_size = int(cfg_rows["start"].iloc[0])
                items_df = df[df.get("type", pd.Series(dtype=str)).isin(["snake", "ladder"])]
            items = items_df.to_dict(orient="records")
        else:
            raise ConfigError("Unsupported config extension; use .json or .csv")
    except json.JSONDecodeError as e:
        raise ConfigError(f"Corrupt JSON: {e}")
    except (ValueError, KeyError, IndexError) as e:
        raise ConfigError(f"Invalid configuration values: {e}")
    else:
        snakes, ladders = _build_entities(items)
        return board_size, snakes, ladders, extras
    finally:
        # placeholder for any cleanup if needed
        pass