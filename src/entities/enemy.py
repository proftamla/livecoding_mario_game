"""Horizontal patrol model and immutable blueprint/view, independent of Pygame."""
from dataclasses import dataclass
from math import isfinite
from src.systems.geometry import AABB


@dataclass(frozen=True)
class EnemyDefinition:
    x: float
    y: float
    patrol_min: float
    patrol_max: float
    speed: float = 90.0
    direction: int = 1
    width: int = 36
    height: int = 32

    def __post_init__(self):
        if not all(isfinite(v) for v in (self.x, self.y, self.patrol_min, self.patrol_max, self.speed, self.width, self.height)):
            raise ValueError("Enemy geometry and speed must be finite")
        if not self.patrol_min <= self.x <= self.patrol_max or self.patrol_min >= self.patrol_max:
            raise ValueError("Enemy needs a valid patrol interval containing its start")
        if self.speed <= 0 or self.direction not in (-1, 1) or self.width <= 0 or self.height <= 0:
            raise ValueError("Enemy speed/size must be positive and direction -1 or 1")


@dataclass(frozen=True)
class EnemyView:
    bounds: AABB
    direction: int


@dataclass
class Enemy:
    definition: EnemyDefinition
    x: float
    direction: int

    @classmethod
    def from_definition(cls, definition: EnemyDefinition) -> "Enemy":
        return cls(definition, definition.x, definition.direction)

    @property
    def bounds(self) -> AABB:
        d = self.definition
        return AABB(self.x, d.y, d.width, d.height)

    def step(self, dt: float) -> None:
        """Clamp the left edge to its authored endpoints, then face inward.

        Excess travel is discarded on a boundary step, matching the approved
        clamp-and-reverse design. Normal gameplay uses 1/120-second steps.
        """
        if not isfinite(dt) or dt < 0:
            raise ValueError("Enemy timestep must be finite and non-negative")
        if dt == 0:
            return
        d = self.definition
        self.x += self.direction * d.speed * dt
        if self.x >= d.patrol_max:
            self.x, self.direction = d.patrol_max, -1
        elif self.x <= d.patrol_min:
            self.x, self.direction = d.patrol_min, 1

    def snapshot(self) -> EnemyView:
        return EnemyView(self.bounds, self.direction)
