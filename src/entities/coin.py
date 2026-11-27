"""Immutable collectible data; no rendering dependency."""

from dataclasses import dataclass
from src.systems.geometry import AABB


@dataclass(frozen=True)
class Coin:
    bounds: AABB
