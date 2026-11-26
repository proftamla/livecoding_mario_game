"""A read-only view of loop diagnostics for the renderer."""

from dataclasses import dataclass


@dataclass(frozen=True)
class LoopStats:
    frame_count: int = 0
    update_count: int = 0
    simulation_seconds: float = 0.0
    fps: float = 0.0
