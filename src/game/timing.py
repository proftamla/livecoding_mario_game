"""Deterministic fixed-step timing, independent of Pygame and rendering."""

from collections.abc import Callable
from math import isfinite

from src.game.config import FIXED_DT, MAX_FRAME_SECONDS, MAX_UPDATES_PER_FRAME


class FixedStepTimer:
    """Carry fractional time between frames, limiting catch-up after stalls."""

    def __init__(self) -> None:
        self.accumulator = 0.0

    def advance(self, elapsed: float, update: Callable[[float], None]) -> int:
        """Call update with equal time steps and return the number executed."""
        if not isfinite(elapsed) or elapsed < 0:
            raise ValueError("Elapsed time must be finite and non-negative")
        self.accumulator += min(elapsed, MAX_FRAME_SECONDS)
        steps = 0
        # The tolerance absorbs rounding at exact step boundaries, not real time.
        while self.accumulator + 1e-12 >= FIXED_DT and steps < MAX_UPDATES_PER_FRAME:
            update(FIXED_DT)
            self.accumulator = max(0.0, self.accumulator - FIXED_DT)
            steps += 1
        if self.accumulator >= FIXED_DT:
            self.accumulator %= FIXED_DT
        return steps
