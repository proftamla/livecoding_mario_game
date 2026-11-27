"""Player data and movement rules, independent of Pygame."""

from dataclasses import dataclass
from math import isfinite

from src.systems.geometry import AABB

from src.game.config import JUMP_SPEED, PLAYER_SIZE, PLAYER_SPAWN, PLAYER_SPEED, MAX_HEALTH, DAMAGE_IMMUNITY_SECONDS


@dataclass(frozen=True)
class PlayerView:
    """Read-only geometry and velocity for the presentation adapter."""

    x: float
    y: float
    width: int
    height: int
    vx: float
    vy: float
    grounded: bool
    health: int = MAX_HEALTH
    immunity_remaining: float = 0.0
    facing: int = 1


@dataclass
class Player:
    x: float = PLAYER_SPAWN[0]
    y: float = PLAYER_SPAWN[1]
    width: int = PLAYER_SIZE[0]
    height: int = PLAYER_SIZE[1]
    speed: float = PLAYER_SPEED
    vx: float = 0.0
    vy: float = 0.0
    grounded: bool = True
    health: int = MAX_HEALTH
    immunity_remaining: float = 0.0
    facing: int = 1

    @property
    def bounds(self) -> AABB:
        return AABB(self.x, self.y, self.width, self.height)

    def set_horizontal(self, direction: int) -> None:
        """Choose velocity; PhysicsSystem owns movement and solid resolution."""
        self.vx = direction * self.speed
        if direction:
            self.facing = 1 if direction > 0 else -1

    def request_jump(self) -> bool:
        """Apply one upward impulse only when supported by a solid surface."""
        if not self.grounded:
            return False
        self.vy = -JUMP_SPEED
        self.grounded = False
        return True

    def tick_immunity(self, dt: float) -> None:
        if not isfinite(dt) or dt < 0:
            raise ValueError("Immunity timestep must be finite and non-negative")
        remaining = self.immunity_remaining - dt
        self.immunity_remaining = 0.0 if remaining <= 1e-9 else remaining

    def take_damage(self, *, bypass_immunity: bool = False) -> bool:
        """Apply one point at most, preserving a non-negative health value."""
        if self.health <= 0 or (self.immunity_remaining > 0 and not bypass_immunity):
            return False
        self.health = max(0, self.health - 1)
        self.immunity_remaining = DAMAGE_IMMUNITY_SECONDS
        return True

    def respawn(self, spawn: tuple[float, float], grounded: bool) -> None:
        self.x, self.y = spawn
        self.facing = 1
        self.vx = self.vy = 0.0
        self.grounded = grounded
        self.immunity_remaining = DAMAGE_IMMUNITY_SECONDS

    def snapshot(self) -> PlayerView:
        return PlayerView(self.x, self.y, self.width, self.height, self.vx, self.vy, self.grounded,
                          self.health, self.immunity_remaining, self.facing)
