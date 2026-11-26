"""Runtime ownership: one fresh player and immutable solid surfaces."""

from dataclasses import dataclass
from src.entities.player import Player
from src.entities.platform import Platform
from src.levels.definition import DEFAULT_LEVEL, LevelDefinition
from src.systems.geometry import AABB, CONTACT_EPSILON


@dataclass
class Level:
    player: Player
    platforms: tuple[Platform, ...]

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
        return cls(player, definition.platforms)

    @property
    def solids(self) -> tuple[AABB, ...]:
        return tuple(platform.bounds for platform in self.platforms)
