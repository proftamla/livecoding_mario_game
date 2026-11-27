"""Own event processing, fixed-step updates, rendering and cleanup."""

import pygame

from src.entities.player import Player
from src.levels.level import Level
from src.systems.input_frame import InputFrame
from src.systems.input_manager import InputManager
from src.systems.physics import PhysicsSystem
from src.systems.damage import DamageSystem
from src.systems.projectiles import ProjectileSystem

from src.game.config import FIXED_DT, TARGET_FPS, WINDOW_SIZE, WINDOW_TITLE
from src.game.loop_stats import LoopStats
from src.game.timing import FixedStepTimer
from src.game.state import GameState
from src.ui.renderer import Renderer


class Game:
    """Coordinate input, level-owned player updates, solid physics and rendering."""

    def __init__(
        self, renderer: Renderer, input_manager: InputManager | None = None
    ) -> None:
        self.renderer = renderer
        self.timer = FixedStepTimer()
        self.stats = LoopStats()
        self.running = False
        self.state = GameState.PLAYING
        self.level = Level.from_definition()
        self.physics = PhysicsSystem()
        self.damage = DamageSystem()
        self.projectiles = ProjectileSystem()
        self.input_manager = input_manager if input_manager is not None else InputManager()
        self.input = InputFrame()
        self.pending_jump = False
        self.pending_fire = False

    @property
    def player(self) -> Player:
        """Expose the level-owned player to updates and diagnostic helpers."""
        return self.level.player

    def update(self, dt: float) -> None:
        """Advance the player and diagnostics by one equal simulation step."""
        if self.state is not GameState.PLAYING:
            return
        self.player.tick_immunity(dt)
        self.projectiles.tick_cooldown(self.level, dt)
        if self.pending_jump:
            self.player.request_jump()
            self.pending_jump = False
            # Jump edge is consumed even when airborne.
        self.physics.step_player(self.player, dt, self.level.solids, self.input.horizontal)
        for enemy in self.level.enemies:
            enemy.step(dt)
        fell = self.damage.handle_fall(self.level)
        if fell:
            self.level.projectiles = ()
            self.pending_fire = False
        else:
            self.level.collect_coins()
            if self.pending_fire:
                self.projectiles.try_fire(self.level)
            self.pending_fire = False
            self.projectiles.step(self.level, dt)
            self.damage.handle_enemy_contact(self.level)
        if self.player.health <= 0:
            self.state = GameState.GAME_OVER
            self.pending_jump = False
            self.pending_fire = False
        elif not fell and self.level.goal is not None and self.player.bounds.overlaps(self.level.goal.bounds):
            self.state = GameState.WON
            self.pending_jump = False
            self.pending_fire = False
        self.stats = LoopStats(
            frame_count=self.stats.frame_count,
            update_count=self.stats.update_count + 1,
            simulation_seconds=(self.stats.update_count + 1) * dt,
            fps=self.stats.fps,
        )

    def process_frame(
        self, elapsed: float, fps: float = 0.0, input_frame: InputFrame | None = None
    ) -> None:
        """Advance updates separately from drawing; elapsed is measured in seconds."""
        if input_frame is not None and input_frame.restart_pressed:
            if self.restart():
                return  # Show the fresh run without consuming old frame time/input.
        if input_frame is not None:
            self.input = input_frame
            if input_frame.focus_lost:
                self.pending_jump = False
                self.pending_fire = False
            self.pending_jump = self.pending_jump or input_frame.jump_pressed
            self.pending_fire = self.pending_fire or input_frame.fire_pressed
        if self.state is GameState.PLAYING:
            self.timer.advance(elapsed, self.update)
        if self.state is not GameState.PLAYING:
            self.pending_jump = False
            self.pending_fire = False
            self.input = InputFrame()
            self.timer.accumulator = 0.0
        self.stats = LoopStats(
            frame_count=self.stats.frame_count + 1,
            update_count=self.stats.update_count,
            simulation_seconds=self.stats.update_count * FIXED_DT,
            fps=fps,
        )

    def _start_run(self) -> None:
        """Replace all mutable run state; keep display and injected adapters."""
        self.timer = FixedStepTimer()
        self.stats = LoopStats()
        self.level = Level.from_definition()
        self.input = InputFrame()
        self.pending_jump = False
        self.pending_fire = False
        self.input_manager.reset()
        self.state = GameState.PLAYING

    def restart(self) -> bool:
        if self.state not in (GameState.GAME_OVER, GameState.WON):
            return False
        self._start_run()
        return True

    def run(self) -> None:
        """Poll events every frame and pace rendering without busy waiting."""
        self._start_run()
        try:
            pygame.display.init()
            pygame.font.init()
            screen = pygame.display.set_mode(WINDOW_SIZE)
            pygame.display.set_caption(WINDOW_TITLE)
            clock = pygame.time.Clock()
            self.running = True
            while self.running:
                elapsed = clock.tick(TARGET_FPS) / 1000.0
                input_frame = self.input_manager.poll()
                if input_frame.quit_requested:
                    self.running = False
                # Quit takes priority: no update or drawing after an exit request.
                if not self.running:
                    break
                self.process_frame(elapsed, clock.get_fps(), input_frame)
                self.renderer.draw(screen, self.stats, self.player.snapshot(), self.level.platforms,
                                   self.level.coins, self.level.score,
                                   tuple(enemy.snapshot() for enemy in self.level.enemies), self.state, self.level.goal,
                                   tuple(shot.bounds for shot in self.level.projectiles))
                pygame.display.flip()
        finally:
            self.running = False
            pygame.quit()
