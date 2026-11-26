"""Player data and movement rules, independent of Pygame."""

from dataclasses import dataclass

from src.game.config import JUMP_SPEED, PLAYER_SIZE, PLAYER_SPAWN, PLAYER_SPEED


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

    def move_horizontal(self, direction: int, dt: float, world_width: int) -> None:
        """Move at constant speed, clamping the entire body inside the window."""
        self.vx = direction * self.speed
        proposed_x = self.x + self.vx * dt
        self.x = max(0.0, min(proposed_x, world_width - self.width))
        if (self.x == 0.0 and direction < 0) or (
            self.x == world_width - self.width and direction > 0
        ):
            self.vx = 0.0

    def request_jump(self) -> bool:
        """Apply one upward impulse only when supported by the floor."""
        if not self.grounded:
            return False
        self.vy = -JUMP_SPEED
        self.grounded = False
        return True

    def snapshot(self) -> PlayerView:
        return PlayerView(self.x, self.y, self.width, self.height, self.vx, self.vy, self.grounded)
