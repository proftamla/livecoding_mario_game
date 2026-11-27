"""Explicit gameplay states; victory is introduced in Milestone 10."""
from enum import Enum, auto


class GameState(Enum):
    PLAYING = auto()
    GAME_OVER = auto()
