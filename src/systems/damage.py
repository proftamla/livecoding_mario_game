"""Damage triggers, independent of rendering and terminal game states."""
from src.game.config import FALL_Y
from src.levels.level import Level


class DamageSystem:
    def handle_fall(self, level: Level) -> bool:
        """Falls take priority and suppress every other trigger this step."""
        player = level.player
        if player.y < FALL_Y:
            return False
        if player.take_damage(bypass_immunity=True) and player.health > 0:
            player.respawn(level.spawn, level.spawn_grounded)
        return True

    def handle_enemy_contact(self, level: Level) -> bool:
        if any(level.player.bounds.overlaps(enemy.bounds) for enemy in level.enemies):
            return level.player.take_damage()
        return False
