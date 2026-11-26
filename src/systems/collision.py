"""Axis-separated swept face crossings against static solid rectangles."""

from collections.abc import Sequence
from src.entities.player import Player
from src.systems.geometry import AABB, CONTACT_EPSILON


class CollisionManager:
    def move_and_resolve(
        self, player: Player, solids: Sequence[AABB], axis: str, delta: float
    ) -> bool:
        """Move to the nearest crossed face; return whether motion was blocked.

        Valid initial positions do not penetrate solids. Orthogonal overlap is
        strict so standing on a top face does not block horizontal walking.
        """
        if axis not in ("x", "y"):
            raise ValueError("Collision axis must be x or y")
        if delta == 0:
            return False
        start = player.x if axis == "x" else player.y
        size = player.width if axis == "x" else player.height
        target = start + delta
        blocked = False
        for solid in solids:
            if axis == "x":
                overlap = player.y < solid.bottom - CONTACT_EPSILON and player.y + player.height > solid.y + CONTACT_EPSILON
                low, high = solid.x, solid.right
            else:
                overlap = player.x < solid.right - CONTACT_EPSILON and player.x + player.width > solid.x + CONTACT_EPSILON
                low, high = solid.y, solid.bottom
            if not overlap:
                continue
            if delta > 0 and start + size <= low + CONTACT_EPSILON and target + size >= low:
                target = min(target, low - size)
                blocked = True
            elif delta < 0 and start >= high - CONTACT_EPSILON and target <= high:
                target = max(target, high)
                blocked = True
        if axis == "x":
            player.x = target
        else:
            player.y = target
        return blocked
