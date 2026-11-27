"""Native game over/restart through ordinary movement and SDL key events."""
import json
from pathlib import Path
from time import monotonic
import pygame
from src.game.config import PLAYER_SPAWN
from src.game.game import Game
from src.game.state import GameState
from src.ui.renderer import Renderer


class RestartProbe(Renderer):
    def __init__(self):
        super().__init__()
        self.game = None
        self.stage = 0
        self.started = monotonic()
        self.results = []
        self.health = 3
        self.driver = None

    def post(self, kind, key):
        pygame.event.post(pygame.event.Event(kind, key=key))

    def record(self, name, player, score):
        self.results.append(dict(stage=name, health=player.health, score=score, passed=True))

    def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        super().draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
        self.driver = pygame.display.get_driver()
        assert self.driver == 'cocoa'
        if monotonic() - self.started > 20:
            raise AssertionError(f'Restart stage timeout: {self.stage}')
        if self.stage == 0:
            self.post(pygame.KEYDOWN, pygame.K_a)
            self.stage = 1
        elif self.stage == 1:
            if player.health < self.health:
                self.record(f'fall reduces health to {player.health}', player, score)
                self.health = player.health
            if state is GameState.GAME_OVER:
                assert player.health == 0
                self.post(pygame.KEYUP, pygame.K_a)
                self.frozen = (player, enemies, coins, score, stats.update_count)
                self.terminal_time = monotonic()
                pygame.image.save(screen, 'docs/screenshots/milestone-9-game-over.png')
                self.stage = 2
        elif self.stage == 2:
            assert (player, enemies, coins, score, stats.update_count) == self.frozen
            if monotonic() - self.terminal_time > .3:
                self.record('game over freezes gameplay', player, score)
                self.post(pygame.KEYDOWN, pygame.K_r)
                self.post(pygame.KEYDOWN, pygame.K_d)
                self.post(pygame.KEYDOWN, pygame.K_SPACE)
                self.stage = 3
        elif self.stage == 3:
            assert state is GameState.PLAYING and player.health == 3
            assert (player.x, player.y) == PLAYER_SPAWN
            assert player.vx == player.vy == 0 and player.immunity_remaining == 0
            assert score == 0 and len(coins) == 4
            assert enemies[0].bounds.x == 560 and enemies[0].direction == 1
            assert stats.update_count == 0 and self.game.timer.accumulator == 0
            self.record('R restores fresh run and clears old input', player, score)
            pygame.image.save(screen, 'docs/screenshots/milestone-9-restart.png')
            self.fresh_level = self.game.level
            self.post(pygame.KEYUP, pygame.K_r)
            self.post(pygame.KEYDOWN, pygame.K_r)
            self.stage = 4
        elif self.stage == 4:
            assert self.game.level is self.fresh_level and stats.update_count > 0
            self.record('R ignored during play', player, score)
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            self.stage = 5


def main():
    probe = RestartProbe()
    probe.game = Game(probe)
    probe.game.run()
    report = dict(driver=probe.driver, physical_input_tested=False, fixtures_used=False,
                  stages=probe.results, clean_exit=not pygame.display.get_init())
    Path('docs/testing/milestone-9-native-results.json').write_text(json.dumps(report, indent=2)+'\n')
    assert len(probe.results) == 6 and report['clean_exit']
    print(json.dumps(report, indent=2), flush=True)


if __name__ == '__main__':
    main()
