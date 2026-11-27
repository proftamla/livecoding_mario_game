"""Verify patrol endpoints and coin regression through the native game loop."""
import json
from pathlib import Path
from time import monotonic
import pygame
from src.game.game import Game
from src.ui.renderer import Renderer


class EnemyProbe(Renderer):
    def __init__(self):
        super().__init__()
        self.started = monotonic()
        self.results = []
        self.endpoints = set()
        self.moving = False
        self.done = False
        self.driver = None

    def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        super().draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
        self.driver = pygame.display.get_driver()
        assert self.driver == 'cocoa'
        assert len(enemies) == 1
        e = enemies[0]
        assert 520 <= e.bounds.x <= 640 and e.bounds.y == 374
        # Reversal can occur between render frames: the inward direction proves
        # the endpoint was processed by a fixed update.
        if not self.endpoints and e.direction == -1:
            self.endpoints.add('right')
            self.results.append(dict(stage='right endpoint reversal', passed=True, x=e.bounds.x))
        elif 'right' in self.endpoints and 'left' not in self.endpoints and e.direction == 1:
            self.endpoints.add('left')
            self.results.append(dict(stage='left endpoint reversal', passed=True, x=e.bounds.x))
            pygame.image.save(screen, 'docs/screenshots/milestone-7-enemy.png')
            pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_d))
            self.moving = True
        if self.moving and player.x >= 610 and not self.done:
            assert score == 10 and len(coins) == 3
            self.results.append(dict(stage='movement and coin collection retained', passed=True, score=score))
            pygame.event.post(pygame.event.Event(pygame.KEYUP, key=pygame.K_d))
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            self.done = True
        if monotonic() - self.started > 12:
            raise AssertionError('Native enemy check timed out')


def main():
    probe = EnemyProbe()
    Game(probe).run()
    report = dict(driver=probe.driver, physical_input_tested=False, fixtures_used=False,
                  stages=probe.results, clean_exit=not pygame.display.get_init())
    Path('docs/testing/milestone-7-native-results.json').write_text(json.dumps(report, indent=2)+'\n')
    assert len(probe.results) == 3 and report['clean_exit']
    print(json.dumps(report, indent=2), flush=True)


if __name__ == '__main__':
    main()
