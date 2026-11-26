"""Vertical physics with a temporary flat floor, without Pygame imports."""

from src.entities.player import Player
from src.game.config import GRAVITY, GROUND_Y, MAX_FALL_SPEED


class PhysicsSystem:
    def step_player(self, player: Player, dt: float) -> None:
        """Apply gravity, move vertically, and resolve downward floor contact."""
        player.grounded = False
        player.vy = min(player.vy + GRAVITY * dt, MAX_FALL_SPEED)
        player.y += player.vy * dt
        if player.vy >= 0 and player.y + player.height >= GROUND_Y:
            player.y = GROUND_Y - player.height
            player.vy = 0.0
            player.grounded = True
