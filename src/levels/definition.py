"""Immutable level blueprint, with no Pygame dependency."""

from dataclasses import dataclass
from src.entities.platform import Platform
from src.entities.coin import Coin
from src.entities.goal import Goal
from src.entities.enemy import EnemyDefinition
from src.game.config import GROUND_Y, PLAYER_SPAWN, WINDOW_SIZE
from src.systems.geometry import AABB


@dataclass(frozen=True)
class LevelDefinition:
    spawn: tuple[float, float]
    platforms: tuple[Platform, ...]
    coins: tuple[Coin, ...] = ()
    enemies: tuple[EnemyDefinition, ...] = ()
    goal: Goal | None = None


# Tall side solids retain the previous horizontal window boundaries in midair.
GROUND_AND_WALLS = (
    Platform(AABB(0, GROUND_Y, WINDOW_SIZE[0], WINDOW_SIZE[1] - GROUND_Y), "Ground"),
    Platform(AABB(-32, -10000, 32, 20000), "Left boundary"),
    Platform(AABB(WINDOW_SIZE[0], -10000, 32, 20000), "Right boundary"),
)
# The leftmost 120 pixels are a fall area; custom test definitions retain
# GROUND_AND_WALLS as a full-width floor fixture.
DEFAULT_LEVEL = LevelDefinition(PLAYER_SPAWN, (
    Platform(AABB(120, GROUND_Y, WINDOW_SIZE[0] - 120, WINDOW_SIZE[1] - GROUND_Y), "Ground"),
) + GROUND_AND_WALLS[1:] + (
    Platform(AABB(160, 326, 160, 18), "Left platform"),
    Platform(AABB(680, 326, 160, 18), "Right platform"),
), coins=(
    Coin(AABB(370, 368, 20, 24)),
    Coin(AABB(570, 368, 20, 24)),
    Coin(AABB(220, 288, 20, 24)),
    Coin(AABB(740, 288, 20, 24)),
), enemies=(EnemyDefinition(x=560, y=GROUND_Y - 32, patrol_min=520, patrol_max=640),),
    goal=Goal(AABB(880, GROUND_Y - 80, 40, 80)))
