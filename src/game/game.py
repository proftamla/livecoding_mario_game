"""Own the window lifecycle; simulation is introduced in Milestone 2."""

import pygame

from src.game.config import WINDOW_SIZE, WINDOW_TITLE
from src.ui.renderer import Renderer


class Game:
    """Open a static window, keep it responsive, and release its resources."""

    def __init__(self, renderer: Renderer) -> None:
        self.renderer = renderer

    def run(self) -> None:
        """Wait for window events without introducing a gameplay update loop."""
        try:
            pygame.display.init()
            pygame.font.init()
            screen = pygame.display.set_mode(WINDOW_SIZE)
            pygame.display.set_caption(WINDOW_TITLE)
            self.renderer.draw(screen)
            pygame.display.flip()

            # A window needs event handling even before animation exists.
            # Waiting blocks until an event arrives, avoiding a busy loop.
            while True:
                event = pygame.event.wait()
                if event.type == pygame.QUIT:
                    break
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    break
                if event.type == pygame.WINDOWEXPOSED:
                    self.renderer.draw(screen)
                    pygame.display.flip()
        finally:
            pygame.quit()
