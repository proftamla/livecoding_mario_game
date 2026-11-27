"""Runtime ownership: fresh player/enemies, remaining coins, score and solids."""

from dataclasses import dataclass
from src.entities.player import Player
from src.entities.projectile import Projectile
from src.entities.coin import Coin
from src.entities.goal import Goal
from src.entities.enemy import Enemy
from src.game.config import COIN_POINTS
from src.entities.platform import Platform
from src.levels.definition import DEFAULT_LEVEL, LevelDefinition
from src.systems.geometry import AABB, CONTACT_EPSILON


@dataclass
class Level:
    player: Player
    platforms: tuple[Platform, ...]
    coins: tuple[Coin, ...] = ()
    score: int = 0
    enemies: tuple[Enemy, ...] = ()
    spawn: tuple[float, float] = DEFAULT_LEVEL.spawn
    spawn_grounded: bool = True
    goal: Goal | None = None
    projectiles: tuple[Projectile, ...] = ()
    fire_cooldown: float = 0.0

    @classmethod
    def from_definition(cls, definition: LevelDefinition = DEFAULT_LEVEL) -> "Level":
        player = Player(x=definition.spawn[0], y=definition.spawn[1], grounded=False)
        bounds = player.bounds
        if any(bounds.overlaps(platform.bounds) for platform in definition.platforms):
            raise ValueError("Level spawn must not penetrate a solid")
        player.grounded = any(
            abs(bounds.bottom - platform.bounds.y) <= CONTACT_EPSILON
            and bounds.x < platform.bounds.right - CONTACT_EPSILON
            and bounds.right > platform.bounds.x + CONTACT_EPSILON
            for platform in definition.platforms
        )
        return cls(player, definition.platforms, definition.coins,
                   enemies=tuple(Enemy.from_definition(d) for d in definition.enemies),
                   spawn=definition.spawn, spawn_grounded=player.grounded, goal=definition.goal)

    def collect_coins(self) -> int:
        """Remove overlapping coins and award points once for each removal."""
        remaining = tuple(coin for coin in self.coins if not self.player.bounds.overlaps(coin.bounds))
        collected = len(self.coins) - len(remaining)
        self.coins = remaining
        self.score += collected * COIN_POINTS
        return collected

    @property
    def solids(self) -> tuple[AABB, ...]:
        return tuple(platform.bounds for platform in self.platforms)
