"""Compose original artwork, simulation-driven animation and a compact HUD."""
import pygame
from src.entities.player import PlayerView
from src.entities.platform import Platform
from src.entities.coin import Coin
from src.entities.goal import Goal
from src.entities.enemy import EnemyView
from src.systems.geometry import AABB
from src.game.loop_stats import LoopStats
from src.game.state import GameState
from src.ui.art import GameArt
from src.ui.hud import HUD


class Renderer:
    def __init__(self):
        self.art = None
        self.hud = HUD()
        self.display = None

    def draw(self, screen: pygame.Surface, stats: LoopStats, player: PlayerView,
             platforms: tuple[Platform, ...] = (), coins: tuple[Coin, ...] = (),
             score: int = 0, enemies: tuple[EnemyView, ...] = (),
             state: GameState = GameState.PLAYING, goal: Goal | None = None,
             projectiles: tuple[AABB, ...] = ()) -> None:
        # Rebuild cached resources when a new display is created (e.g. a new run()
        # after pygame.quit), not every frame or every in-game restart.
        if self.art is None or self.display is not pygame.display.get_surface() or self.art.size != screen.get_size():
            self.art = GameArt(screen.get_size())
            self.display = pygame.display.get_surface()
        art = self.art
        seconds = stats.simulation_seconds
        screen.blit(art.background,(0,0))
        art.terrain(screen,platforms)
        art.goal(screen,goal,seconds)
        for coin in coins:
            art.coin(screen,coin,seconds)
        for enemy in enemies:
            art.enemy(screen,enemy,seconds)
        for shot in projectiles:
            rect = pygame.Rect(round(shot.x),round(shot.y),round(shot.width),round(shot.height))
            pygame.draw.ellipse(screen,(239,112,42),rect.inflate(6,4))
            pygame.draw.ellipse(screen,(255,235,142),rect)
        art.player(screen,player,seconds)
        self.hud.draw(screen,art,player,score,coins,state)
