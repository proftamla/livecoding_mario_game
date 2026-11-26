"""Own event processing, fixed-step updates, rendering and cleanup."""

import pygame

from src.game.config import FIXED_DT, TARGET_FPS, WINDOW_SIZE, WINDOW_TITLE
from src.game.loop_stats import LoopStats
from src.game.timing import FixedStepTimer
from src.ui.renderer import Renderer


class Game:
    """Run the application; player and level behavior arrive in later milestones."""

    def __init__(self, renderer: Renderer) -> None:
        self.renderer = renderer
        self.timer = FixedStepTimer()
        self.stats = LoopStats()
        self.running = False

    def update(self, dt: float) -> None:
        """Advance the diagnostic simulation clock, ready for future game rules."""
        self.stats = LoopStats(
            frame_count=self.stats.frame_count,
            update_count=self.stats.update_count + 1,
            simulation_seconds=(self.stats.update_count + 1) * dt,
            fps=self.stats.fps,
        )

    def process_frame(self, elapsed: float, fps: float = 0.0) -> None:
        """Advance updates separately from drawing; elapsed is measured in seconds."""
        self.timer.advance(elapsed, self.update)
        self.stats = LoopStats(
            frame_count=self.stats.frame_count + 1,
            update_count=self.stats.update_count,
            simulation_seconds=self.stats.update_count * FIXED_DT,
            fps=fps,
        )

    def run(self) -> None:
        """Poll events every frame and pace rendering without busy waiting."""
        self.timer = FixedStepTimer()
        self.stats = LoopStats()
        try:
            pygame.display.init()
            pygame.font.init()
            screen = pygame.display.set_mode(WINDOW_SIZE)
            pygame.display.set_caption(WINDOW_TITLE)
            clock = pygame.time.Clock()
            self.running = True
            while self.running:
                elapsed = clock.tick(TARGET_FPS) / 1000.0
                for event in pygame.event.get():
                    if event.type == pygame.QUIT or (
                        event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
                    ):
                        self.running = False
                # Quit takes priority: no update or drawing after an exit request.
                if not self.running:
                    break
                self.process_frame(elapsed, clock.get_fps())
                self.renderer.draw(screen, self.stats)
                pygame.display.flip()
        finally:
            self.running = False
            pygame.quit()
