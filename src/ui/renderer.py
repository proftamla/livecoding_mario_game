"""Draw a placeholder player and diagnostics without changing game state."""

import pygame

from src.entities.player import PlayerView
from src.entities.platform import Platform
from src.entities.coin import Coin
from src.entities.goal import Goal
from src.systems.geometry import AABB
from src.entities.enemy import EnemyView
from src.game.config import ACCENT_COLOR, BACKGROUND_COLOR, TEXT_COLOR
from src.game.loop_stats import LoopStats
from src.game.state import GameState


class Renderer:
    def draw(self, screen: pygame.Surface, stats: LoopStats, player: PlayerView, platforms: tuple[Platform, ...] = (),
             coins: tuple[Coin, ...] = (), score: int = 0, enemies: tuple[EnemyView, ...] = (), state: GameState = GameState.PLAYING, goal: Goal | None = None, projectiles: tuple[AABB, ...] = ()) -> None:
        screen.fill(BACKGROUND_COLOR)
        title_font = pygame.font.Font(None, 44)
        body_font = pygame.font.Font(None, 27)
        fps = f"{stats.fps:.1f}" if stats.fps else "warming up"
        lines = (
            ("PLATFORM ADVENTURE", title_font, TEXT_COLOR, 48),
            ("Milestone 11 | Projectiles", body_font, ACCENT_COLOR, 90),
            ("Move: Arrows / A / D   |   Space: jump   |   F: fire   |   Escape: exit", body_font, TEXT_COLOR, 130),
            (f"Score: {score}   |   Coins remaining: {len(coins)}   |   10 points per coin", body_font, (255, 211, 94), 175),
            (f"Health: {player.health} / 3   |   Immunity: {player.immunity_remaining:.1f}s   |   Left edge: pit", body_font, TEXT_COLOR, 210),
            (f"X: {player.x:.1f}   Y: {player.y:.1f}   Vertical speed: {player.vy:.0f}", body_font, TEXT_COLOR, 470),
            (f"{'GROUNDED' if player.grounded else 'AIRBORNE'} | Reach the green flag. R restarts after game over or victory.", body_font, TEXT_COLOR, 450),
            (f"FPS: {fps}   Frames: {stats.frame_count}   Updates: {stats.update_count}", body_font, TEXT_COLOR, 495),
        )
        for platform in platforms:
            if "boundary" in platform.label:
                continue
            bounds = platform.bounds
            rect = pygame.Rect(round(bounds.x), round(bounds.y), round(bounds.width), round(bounds.height))
            if platform.label == "Ground":
                pygame.draw.rect(screen, (34, 61, 75), rect)
                pygame.draw.line(screen, ACCENT_COLOR, rect.topleft, rect.topright, width=2)
            else:
                pygame.draw.rect(screen, (82, 116, 143), rect, border_radius=3)
                pygame.draw.line(screen, TEXT_COLOR, rect.topleft, rect.topright, width=2)
        for coin in coins:
            bounds = coin.bounds
            rect = pygame.Rect(round(bounds.x), round(bounds.y), round(bounds.width), round(bounds.height))
            pygame.draw.ellipse(screen, (255, 211, 94), rect)
            pygame.draw.ellipse(screen, TEXT_COLOR, rect, width=2)
        if goal is not None:
            b = goal.bounds
            rect = pygame.Rect(round(b.x), round(b.y), round(b.width), round(b.height))
            pygame.draw.rect(screen, (83, 222, 151), rect, width=2, border_radius=3)
            pygame.draw.line(screen, TEXT_COLOR, (rect.x + 6, rect.y + 5), (rect.x + 6, rect.bottom - 4), width=3)
            pygame.draw.polygon(screen, (83, 222, 151), [(rect.x + 8, rect.y + 6), (rect.right - 4, rect.y + 16), (rect.x + 8, rect.y + 28)])
        for enemy in enemies:
            b = enemy.bounds
            rect = pygame.Rect(round(b.x), round(b.y), round(b.width), round(b.height))
            pygame.draw.rect(screen, (237, 110, 112), rect, border_radius=4)
            pygame.draw.rect(screen, TEXT_COLOR, rect, width=2, border_radius=4)
            eye_x = rect.right - 9 if enemy.direction > 0 else rect.left + 5
            pygame.draw.rect(screen, BACKGROUND_COLOR, (eye_x, rect.top + 8, 4, 6))
        for shot in projectiles:
            pygame.draw.rect(screen, (255, 184, 85),
                             pygame.Rect(round(shot.x), round(shot.y), round(shot.width), round(shot.height)),
                             border_radius=3)
        body = pygame.Rect(round(player.x), round(player.y), player.width, player.height)
        player_color = (255, 211, 94) if player.immunity_remaining > 0 else ACCENT_COLOR
        pygame.draw.rect(screen, player_color, body, border_radius=4)
        pygame.draw.rect(screen, TEXT_COLOR, body, width=2, border_radius=4)

        for text, font, color, y in lines:
            label = font.render(text, True, color)
            screen.blit(label, label.get_rect(center=(screen.get_width() // 2, y)))

        if state in (GameState.GAME_OVER, GameState.WON):
            panel = pygame.Surface((680, 180), pygame.SRCALPHA)
            panel.fill((8, 20, 29, 240))
            screen.blit(panel, (140, 235))
            for text, font, color, y in (
                ("YOU WIN" if state is GameState.WON else "GAME OVER", title_font,
                 (83, 222, 151) if state is GameState.WON else (237, 110, 112), 275),
                (f"Final score: {score}", body_font, TEXT_COLOR, 325),
                ("Press R for a fresh run   |   Escape to exit", body_font, TEXT_COLOR, 370),
            ):
                label = font.render(text, True, color)
                screen.blit(label, label.get_rect(center=(screen.get_width() // 2, y)))
