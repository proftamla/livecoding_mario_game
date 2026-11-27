"""Run a scripted native-window check, not a physical keyboard test.

Run from the repository root: .venv/bin/python -m tools.check_milestone3_native
Uses the real clock, event queue, input adapter, model and renderer. Keep this
window focused during the check; manually changing focus can alter the result.
"""

import json
from pathlib import Path
from time import monotonic

import pygame

from src.game.config import PLAYER_SPAWN, WINDOW_SIZE
from src.game.game import Game
from src.ui.renderer import Renderer


def key(event_type, code):
    return pygame.event.Event(event_type, key=code)


class KeyboardProbe(Renderer):
    def __init__(self):
        super().__init__()
        self.stages = [
            ('warmup', 0.2, [], 'still'),
            ('right arrow', 0.4, [key(pygame.KEYDOWN, pygame.K_RIGHT)], 'right'),
            ('opposite keys', 0.2, [key(pygame.KEYDOWN, pygame.K_LEFT)], 'still'),
            ('left arrow remains', 0.4, [key(pygame.KEYUP, pygame.K_RIGHT)], 'left'),
            ('release', 0.2, [key(pygame.KEYUP, pygame.K_LEFT)], 'still'),
            ('D alias', 0.25, [key(pygame.KEYDOWN, pygame.K_d)], 'right'),
            ('focus loss', 0.2, [pygame.event.Event(pygame.WINDOWFOCUSLOST)], 'still'),
            ('A alias after focus gain', 0.25, [pygame.event.Event(pygame.WINDOWFOCUSGAINED), key(pygame.KEYDOWN, pygame.K_a)], 'left'),
            ('right boundary', 3.2, [key(pygame.KEYUP, pygame.K_a), key(pygame.KEYDOWN, pygame.K_d)], 'right edge'),
            ('left boundary', 3.2, [key(pygame.KEYUP, pygame.K_d), key(pygame.KEYDOWN, pygame.K_a)], 'left edge'),
        ]
        self.index = -1
        self.started = None
        self.start_x = None
        self.results = []
        self.driver = None

    def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        super().draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
        if self.driver is None:
            self.driver = pygame.display.get_driver()
            if self.driver != 'cocoa':
                raise RuntimeError(f'This local check expects Cocoa, got {self.driver}')
        if self.index < 0:
            self.begin_stage(player)
            return
        if monotonic() - self.started < self.stages[self.index][1]:
            return
        label, _, _, expected = self.stages[self.index]
        delta = player.x - self.start_x
        passed = (
            (expected == 'still' and abs(delta) < 0.01)
            or (expected == 'right' and delta > 0)
            or (expected == 'left' and delta < 0)
            or (expected == 'right edge' and player.x == WINDOW_SIZE[0] - player.width)
            or (expected == 'left edge' and player.x == 0)
        ) and player.y == PLAYER_SPAWN[1]
        self.results.append({'stage': label, 'start_x': self.start_x, 'end_x': player.x,
                             'delta_x': delta, 'y': player.y, 'passed': passed})
        print(json.dumps(self.results[-1]), flush=True)
        if label == 'D alias':
            pygame.image.save(screen, 'docs/screenshots/milestone-3-player.png')
        self.begin_stage(player)

    def begin_stage(self, player):
        self.index += 1
        if self.index == len(self.stages):
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            return
        self.start_x = player.x
        self.started = monotonic()
        for event in self.stages[self.index][2]:
            pygame.event.post(event)


def main():
    probe = KeyboardProbe()
    Game(probe).run()
    report = {'driver': probe.driver, 'clean_exit': not pygame.display.get_init(),
              'physical_input_tested': False, 'stages': probe.results}
    Path('docs/testing/milestone-3-native-results.json').write_text(json.dumps(report, indent=2) + '\n')
    assert len(probe.results) == 10 and all(r['passed'] for r in probe.results)
    assert report['clean_exit']
    print('All 10 native scripted stages passed; display released.', flush=True)


if __name__ == '__main__':
    main()
