"""Show loop activity without implementing player or level behavior."""

import pygame

from src.game.config import ACCENT_COLOR, BACKGROUND_COLOR, TEXT_COLOR
from src.game.loop_stats import LoopStats


class Renderer:
    """Read diagnostics to draw a screen; never advance the simulation."""

    def draw(self, screen: pygame.Surface, stats: LoopStats) -> None:
        screen.fill(BACKGROUND_COLOR)
        title_font = pygame.font.Font(None, 48)
        body_font = pygame.font.Font(None, 27)
        fps = f"{stats.fps:.1f}" if stats.fps else "warming up"
        lines = (
            ("PLATFORM ADVENTURE", title_font, TEXT_COLOR, 110),
            ("Milestone 2 | Timed game loop", body_font, ACCENT_COLOR, 175),
            (f"Frames: {stats.frame_count}   Fixed updates: {stats.update_count}", body_font, TEXT_COLOR, 240),
            (f"Simulation: {stats.simulation_seconds:.2f}s   FPS: {fps}", body_font, TEXT_COLOR, 280),
            ("Target: 60 FPS | Fixed update: 120 Hz", body_font, TEXT_COLOR, 320),
            ("Press Escape or close the window to exit.", body_font, TEXT_COLOR, 435),
            ("Player controls arrive in Milestone 3.", body_font, TEXT_COLOR, 470),
        )
        for text, font, color, y in lines:
            label = font.render(text, True, color)
            screen.blit(label, label.get_rect(center=(screen.get_width() // 2, y)))
        # An activity marker visualizes simulation time; it is not a game entity.
        track = pygame.Rect(180, 365, screen.get_width() - 360, 12)
        pygame.draw.rect(screen, (49, 75, 91), track, border_radius=6)
        marker_x = track.left + int((stats.simulation_seconds % 2.0) / 2.0 * (track.width - 16))
        pygame.draw.rect(screen, ACCENT_COLOR, (marker_x, track.top - 2, 16, 16), border_radius=4)
