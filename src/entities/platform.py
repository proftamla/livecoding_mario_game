"""Static solid surface; the same geometry represents ground and platforms."""

from dataclasses import dataclass
from src.systems.geometry import AABB


@dataclass(frozen=True)
class Platform:
    bounds: AABB
    label: str = "Platform"
