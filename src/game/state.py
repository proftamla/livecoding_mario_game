"""Explicit gameplay states for active play and terminal outcomes."""
from enum import Enum, auto


class GameState(Enum):
    PLAYING = auto()
    GAME_OVER = auto()
    WON = auto()
