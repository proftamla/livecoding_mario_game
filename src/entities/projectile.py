"""Projectile motion data with immutable geometry for drawing."""
from dataclasses import dataclass
from src.game.config import PROJECTILE_SIZE, PROJECTILE_LIFETIME
from src.systems.geometry import AABB


@dataclass
class Projectile:
    x: float
    y: float
    vx: float
    remaining: float = PROJECTILE_LIFETIME

    @property
    def bounds(self) -> AABB:
        return AABB(self.x, self.y, *PROJECTILE_SIZE)
