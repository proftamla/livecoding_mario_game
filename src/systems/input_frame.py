"""Plain input data passed to the fixed-step simulation."""

from dataclasses import dataclass


@dataclass(frozen=True)
class InputFrame:
    horizontal: int = 0  # -1 left, 0 neutral, +1 right
    quit_requested: bool = False

    jump_pressed: bool = False
    focus_lost: bool = False
    restart_pressed: bool = False
    fire_pressed: bool = False
