"""Scripted native platform check; fixtures are test setup, not a game feature.

Run: .venv/bin/python -m tools.check_milestone5_native
Keep the window focused. Physical key presses are not simulated by this check.
"""

import json
from pathlib import Path
from time import monotonic

import pygame

from src.entities.player import Player
from src.game.game import Game
from src.systems.input_frame import InputFrame
from src.systems.input_manager import InputManager
from src.ui.renderer import Renderer


class PlatformProbe(Renderer):
    stages = [
        'warmup', 'approach platform', 'jump onto platform', 'stable platform rest',
        'walk off edge', 'fall to ground', 'head contact', 'rightward side contact',
        'leftward side contact', 'fall onto raised platform',
    ]

    def __init__(self, manager):
        super().__init__()
        self.manager = manager
        self.game = None
        self.index = -1
        self.started = 0
        self.results = []
        self.min_y = float('inf')
        self.max_x = float('-inf')
        self.min_x = float('inf')
        self.driver = None

    def post(self, kind, code):
        pygame.event.post(pygame.event.Event(kind, key=code))

    def fixture(self, **values):
        self.game.level.player = Player(**values)
        self.manager.reset()
        self.game.input = InputFrame()
        self.game.pending_jump = False

    def begin(self):
        self.index += 1
        if self.index == len(self.stages):
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            return
        self.started = monotonic()
        self.min_y, self.min_x, self.max_x = float('inf'), float('inf'), float('-inf')
        name = self.stages[self.index]
        if name == 'approach platform':
            self.post(pygame.KEYDOWN, pygame.K_d)
        elif name == 'jump onto platform':
            self.post(pygame.KEYDOWN, pygame.K_SPACE)
        elif name == 'stable platform rest':
            self.post(pygame.KEYUP, pygame.K_d)
            self.post(pygame.KEYUP, pygame.K_SPACE)
        elif name == 'walk off edge':
            self.post(pygame.KEYDOWN, pygame.K_a)
        elif name == 'fall to ground':
            self.post(pygame.KEYUP, pygame.K_a)
        elif name == 'head contact':
            self.fixture(x=720, y=350)
            self.post(pygame.KEYDOWN, pygame.K_SPACE)
        elif name == 'rightward side contact':
            self.fixture(x=640, y=300, grounded=False)
            self.post(pygame.KEYDOWN, pygame.K_d)
        elif name == 'leftward side contact':
            self.fixture(x=840, y=300, grounded=False)
            self.post(pygame.KEYDOWN, pygame.K_a)
        elif name == 'fall onto raised platform':
            self.fixture(x=720, y=100, vy=900, grounded=False)

    def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        super().draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
        if self.driver is None:
            self.driver = pygame.display.get_driver()
            if self.driver != 'cocoa':
                raise RuntimeError(f'Expected Cocoa, got {self.driver}')
        if self.index < 0:
            self.begin()
            return
        name = self.stages[self.index]
        elapsed = monotonic() - self.started
        self.min_y = min(self.min_y, player.y)
        self.min_x = min(self.min_x, player.x)
        self.max_x = max(self.max_x, player.x)
        passed = {
            'warmup': elapsed >= .2 and player.grounded and player.y == 350,
            'approach platform': player.x >= 620 and player.y == 350,
            'jump onto platform': player.grounded and player.y == 270 and player.x > 640,
            'stable platform rest': elapsed >= .25 and self.min_y == 270 and player.y == 270 and player.grounded,
            'walk off edge': player.y > 270 and not player.grounded,
            'fall to ground': player.y == 350 and player.grounded,
            'head contact': elapsed >= .4 and 344 <= self.min_y < 350 and player.grounded,
            'rightward side contact': elapsed >= .1 and self.max_x == 640 and player.vx == 0,
            'leftward side contact': elapsed >= .1 and self.min_x == 840 and player.vx == 0,
            'fall onto raised platform': player.y == 270 and player.grounded,
        }[name]
        if not passed and elapsed < 4.0:
            return
        result = {'stage': name, 'x': player.x, 'y': player.y, 'vx': player.vx,
                  'vy': player.vy, 'grounded': player.grounded,
                  'input_focused': self.manager.focused, 'passed': passed}
        self.results.append(result)
        print(json.dumps(result), flush=True)
        if name == 'stable platform rest':
            pygame.image.save(screen, 'docs/screenshots/milestone-5-platforms.png')
        self.begin()


def main():
    manager = InputManager()
    probe = PlatformProbe(manager)
    game = Game(probe, manager)
    probe.game = game
    game.run()
    report = {'driver': probe.driver, 'physical_input_tested': False,
              'fixtures_used': ['head contact', 'rightward side contact',
                                'leftward side contact', 'fall onto raised platform'],
              'clean_exit': not pygame.display.get_init(), 'stages': probe.results}
    Path('docs/testing/milestone-5-native-results.json').write_text(json.dumps(report, indent=2)+'\n')
    assert len(probe.results) == 10 and all(r['passed'] for r in probe.results)
    assert report['clean_exit']
    print('All 10 native platform stages passed; display released.', flush=True)


if __name__ == '__main__':
    main()
