"""Movement and gravity resolve through geometry, without a scalar floor rule."""

from collections.abc import Sequence
from src.entities.player import Player
from src.game.config import GRAVITY, MAX_FALL_SPEED
from src.systems.collision import CollisionManager
from src.systems.geometry import AABB


class PhysicsSystem:
    def __init__(self) -> None:
        self.collisions = CollisionManager()

    def step_player(
        self, player: Player, dt: float, solids: Sequence[AABB], horizontal: int = 0
    ) -> None:
        player.set_horizontal(horizontal)
        if self.collisions.move_and_resolve(player, solids, "x", player.vx * dt):
            player.vx = 0.0
        player.grounded = False
        player.vy = min(player.vy + GRAVITY * dt, MAX_FALL_SPEED)
        vertical_delta = player.vy * dt
        if self.collisions.move_and_resolve(player, solids, "y", vertical_delta):
            player.grounded = vertical_delta > 0
            player.vy = 0.0
