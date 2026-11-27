"""Native exit reachability, frozen victory and restart using SDL input."""
import json
from pathlib import Path
from time import monotonic
import pygame
from src.game.config import PLAYER_SPAWN
from src.game.game import Game
from src.game.state import GameState
from src.ui.renderer import Renderer


class VictoryProbe(Renderer):
    def __init__(self):
        super().__init__()
        self.game = None
        self.stage = 0
        self.started = monotonic()
        self.results = []
        self.driver = None

    def post(self, kind, key):
        pygame.event.post(pygame.event.Event(kind, key=key))

    def record(self, name, player, score, coins):
        self.results.append(dict(stage=name, health=player.health, score=score,
                                 coins_remaining=len(coins), passed=True))

    def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        super().draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
        self.driver = pygame.display.get_driver()
        assert self.driver == 'cocoa'
        if monotonic() - self.started > 12:
            raise AssertionError(f'Victory stage timeout: {self.stage}')
        if self.stage == 0:
            assert goal is not None
            self.record('visible exit in fresh level', player, score, coins)
            pygame.image.save(screen, 'docs/screenshots/milestone-10-exit.png')
            self.post(pygame.KEYDOWN, pygame.K_d)
            self.stage = 1
        elif self.stage == 1 and state is GameState.WON:
            assert player.health > 0 and len(coins) > 0
            self.record('reach exit alive with coins remaining', player, score, coins)
            self.post(pygame.KEYUP, pygame.K_d)
            self.frozen = (player, enemies, coins, score, stats.update_count)
            self.won_at = monotonic()
            pygame.image.save(screen, 'docs/screenshots/milestone-10-victory.png')
            self.stage = 2
        elif self.stage == 2:
            assert (player, enemies, coins, score, stats.update_count) == self.frozen
            if monotonic() - self.won_at >= .3:
                self.record('victory freezes gameplay', player, score, coins)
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
            assert goal.bounds.x == 880
            assert stats.update_count == 0 and self.game.timer.accumulator == 0
            self.record('R restores fresh run from victory', player, score, coins)
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            self.stage = 4


def main():
    probe = VictoryProbe()
    probe.game = Game(probe)
    probe.game.run()
    report = dict(driver=probe.driver, physical_input_tested=False, fixtures_used=False,
                  stages=probe.results, clean_exit=not pygame.display.get_init())
    Path('docs/testing/milestone-10-native-results.json').write_text(json.dumps(report, indent=2)+'\n')
    assert len(probe.results) == 4 and report['clean_exit']
    print(json.dumps(report, indent=2), flush=True)


if __name__ == '__main__':
    main()
