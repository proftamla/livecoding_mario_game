"""Native SDL-event check of all four coins; no physical keyboard simulation."""
import json
from pathlib import Path
from time import monotonic
import pygame
from src.game.game import Game
from src.systems.input_manager import InputManager
from src.ui.renderer import Renderer


class CoinProbe(Renderer):
    def __init__(self):
        super().__init__()
        self.game = None
        self.stage = 0
        self.started = monotonic()
        self.results = []
        self.driver = None

    def post(self, kind, key):
        pygame.event.post(pygame.event.Event(kind, key=key))

    def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        super().draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
        self.driver = pygame.display.get_driver()
        assert self.driver == 'cocoa', self.driver
        if monotonic() - self.started > 20:
            raise AssertionError(f'Coin stage timed out: {self.stage}, score {score}')
        if self.stage == 0:
            self.post(pygame.KEYDOWN, pygame.K_d)
            self.stage = 1
        elif self.stage == 1 and player.x >= 620:
            self.record('ground coin', score, 10)
            self.post(pygame.KEYDOWN, pygame.K_SPACE)
            self.stage = 2
        elif self.stage == 2 and player.x >= 750 and player.grounded:
            self.record('right platform coin', score, 20)
            self.post(pygame.KEYUP, pygame.K_d)
            self.post(pygame.KEYUP, pygame.K_SPACE)
            pygame.image.save(screen, 'docs/screenshots/milestone-6-coins.png')
            self.post(pygame.KEYDOWN, pygame.K_a)
            self.stage = 3
        elif self.stage == 3 and player.x <= 340 and player.grounded and player.y == 350:
            self.record('left ground coin', score, 30)
            self.post(pygame.KEYDOWN, pygame.K_SPACE)
            self.stage = 4
        elif self.stage == 4 and player.x <= 220 and player.grounded and player.y == 270:
            self.record('left platform coin', score, 40)
            assert not coins
            self.post(pygame.KEYUP, pygame.K_a)
            self.post(pygame.KEYUP, pygame.K_SPACE)
            self.stage = 5
            self.rest_start = monotonic()
        elif self.stage == 5 and monotonic() - self.rest_start >= .3:
            self.record('score stable after collection', score, 40)
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            self.stage = 6

    def record(self, name, score, expected):
        result = dict(stage=name, score=score, expected=expected, passed=score == expected)
        self.results.append(result)
        print(json.dumps(result), flush=True)
        assert result['passed']


def main():
    probe = CoinProbe()
    probe.game = Game(probe, InputManager())
    probe.game.run()
    report = dict(driver=probe.driver, physical_input_tested=False,
                  fixtures_used=False, stages=probe.results,
                  clean_exit=not pygame.display.get_init())
    Path('docs/testing/milestone-6-native-results.json').write_text(json.dumps(report, indent=2)+'\n')
    assert len(probe.results) == 5 and report['clean_exit']
    print('All five native coin stages passed; display released.', flush=True)


if __name__ == '__main__':
    main()
