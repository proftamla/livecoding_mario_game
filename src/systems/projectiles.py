"""Horizontal shots, first-hit sweeps and enemy removal without Pygame."""
from math import isfinite
from src.entities.projectile import Projectile
from src.game.config import FIRE_COOLDOWN, PROJECTILE_SIZE, PROJECTILE_SPEED, WINDOW_SIZE
from src.levels.level import Level
from src.systems.geometry import AABB, CONTACT_EPSILON


def hit_fraction(start: AABB, target: AABB, dx: float) -> float | None:
    """First crossed X face; an existing overlap is an immediate hit."""
    if start.overlaps(target):
        return 0.0
    if start.y >= target.bottom - CONTACT_EPSILON or start.bottom <= target.y + CONTACT_EPSILON:
        return None
    if dx > 0 and start.right <= target.x + CONTACT_EPSILON and start.right + dx >= target.x:
        return max(0.0, (target.x - start.right) / dx)
    if dx < 0 and start.x >= target.right - CONTACT_EPSILON and start.x + dx <= target.right:
        return max(0.0, (target.right - start.x) / dx)
    return None


class ProjectileSystem:
    def tick_cooldown(self, level: Level, dt: float) -> None:
        self._validate_time(dt)
        remaining = level.fire_cooldown - dt
        level.fire_cooldown = 0.0 if remaining <= 1e-9 else remaining

    def try_fire(self, level: Level) -> bool:
        player = level.player
        if player.health <= 0 or level.fire_cooldown > 0:
            return False
        width, height = PROJECTILE_SIZE
        x = player.bounds.right if player.facing > 0 else player.x - width
        y = player.y + (player.height - height) / 2
        level.projectiles += (Projectile(x, y, player.facing * PROJECTILE_SPEED),)
        level.fire_cooldown = FIRE_COOLDOWN
        return True

    def step(self, level: Level, dt: float) -> None:
        self._validate_time(dt)
        if dt == 0:
            return
        survivors = []
        for shot in level.projectiles:
            if shot.remaining <= 0:
                continue
            dx = shot.vx * min(dt, shot.remaining)
            hits = []
            # Priority 0 makes solids win ties with enemies (priority 1).
            for index, solid in enumerate(level.solids):
                fraction = hit_fraction(shot.bounds, solid, dx)
                if fraction is not None:
                    hits.append((fraction, 0, index))
            for index, enemy in enumerate(level.enemies):
                fraction = hit_fraction(shot.bounds, enemy.bounds, dx)
                if fraction is not None:
                    hits.append((fraction, 1, index))
            if hits:
                _, kind, index = min(hits)
                if kind == 1:
                    level.enemies = tuple(e for i, e in enumerate(level.enemies) if i != index)
                continue
            shot.x += dx
            shot.remaining = max(0.0, shot.remaining - dt)
            if shot.remaining > 1e-9 and shot.bounds.right >= 0 and shot.x <= WINDOW_SIZE[0]:
                survivors.append(shot)
        level.projectiles = tuple(survivors)

    @staticmethod
    def _validate_time(dt: float) -> None:
        if not isfinite(dt) or dt < 0:
            raise ValueError("Projectile timestep must be finite and non-negative")
