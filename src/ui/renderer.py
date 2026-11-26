"""Draw a placeholder player and diagnostics without changing game state."""

import pygame

from src.entities.player import PlayerView
from src.game.config import ACCENT_COLOR, BACKGROUND_COLOR, TEXT_COLOR
from src.game.loop_stats import LoopStats


class Renderer:
    def draw(self, screen: pygame.Surface, stats: LoopStats, player: PlayerView) -> None:
        screen.fill(BACKGROUND_COLOR)
        title_font = pygame.font.Font(None, 44)
        body_font = pygame.font.Font(None, 27)
        fps = f"{stats.fps:.1f}" if stats.fps else "warming up"
        lines = (
            ("PLATFORM ADVENTURE", title_font, TEXT_COLOR, 48),
            ("Milestone 3 | Player and keyboard controls", body_font, ACCENT_COLOR, 90),
            ("Move: Left / Right or A / D   |   Escape: exit", body_font, TEXT_COLOR, 130),
            (f"Player X: {player.x:.1f}   Speed: {player.vx:.0f} px/s", body_font, TEXT_COLOR, 170),
            ("Jumping and gravity arrive in Milestone 4.", body_font, TEXT_COLOR, 450),
            (f"FPS: {fps}   Frames: {stats.frame_count}   Updates: {stats.update_count}", body_font, TEXT_COLOR, 495),
        )
        for text, font, color, y in lines:
            label = font.render(text, True, color)
            screen.blit(label, label.get_rect(center=(screen.get_width() // 2, y)))
        # An outline marks the demonstration area; it is not a solid platform.
        pygame.draw.rect(screen, (49, 75, 91), (1, 205, screen.get_width() - 2, 210), width=1)
        body = pygame.Rect(round(player.x), round(player.y), player.width, player.height)
        pygame.draw.rect(screen, ACCENT_COLOR, body, border_radius=4)
        pygame.draw.rect(screen, TEXT_COLOR, body, width=2, border_radius=4)
