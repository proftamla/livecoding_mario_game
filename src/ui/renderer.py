"""Draw the static Milestone 1 screen without owning application state."""

import pygame

from src.game.config import ACCENT_COLOR, BACKGROUND_COLOR, TEXT_COLOR


class Renderer:
    """Presentation stays separate from the window lifecycle and future rules."""

    def draw(self, screen: pygame.Surface) -> None:
        screen.fill(BACKGROUND_COLOR)
        title_font = pygame.font.Font(None, 54)
        body_font = pygame.font.Font(None, 28)
        lines = (
            ("PLATFORM ADVENTURE", title_font, TEXT_COLOR, 170),
            ("Milestone 1 | Project setup and window", body_font, ACCENT_COLOR, 240),
            ("Press Escape or close the window to exit.", body_font, TEXT_COLOR, 305),
            ("Gameplay will be introduced in later milestones.", body_font, TEXT_COLOR, 350),
        )
        for text, font, color, y in lines:
            label = font.render(text, True, color)
            screen.blit(label, label.get_rect(center=(screen.get_width() // 2, y)))
