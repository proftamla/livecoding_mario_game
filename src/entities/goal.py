"""Immutable, non-solid exit trigger shared with the renderer."""
from dataclasses import dataclass
from src.systems.geometry import AABB


@dataclass(frozen=True)
class Goal:
    bounds: AABB
