"""Scripted Cocoa-window jump check; not a physical keyboard test.

Run: .venv/bin/python -m tools.check_milestone4_native
Keep the window focused while the check posts SDL events.
"""

import json
from pathlib import Path
from time import monotonic

import pygame

from src.game.config import PLAYER_SPAWN
from src.game.game import Game
from src.ui.renderer import Renderer
from src.systems.input_manager import InputManager


def key(kind, code):
    return pygame.event.Event(kind, key=code)


class JumpProbe(Renderer):
    def __init__(self, manager):
        super().__init__()
        self.manager = manager
        self.stages = [
            ('grounded warmup', 0.2, [], 'grounded'),
            ('Space starts jump', 0.15, [key(pygame.KEYDOWN, pygame.K_SPACE)], 'rising'),
            ('airborne fresh press rejected', 0.08, [key(pygame.KEYUP, pygame.K_SPACE), key(pygame.KEYDOWN, pygame.K_SPACE)], 'no reset'),
            ('held Space lands without autojump', 0.9, [], 'grounded'),
            ('held Space stays grounded', 0.15, [], 'grounded'),
            ('fresh jump with horizontal movement', 0.15, [key(pygame.KEYUP, pygame.K_SPACE), key(pygame.KEYDOWN, pygame.K_SPACE), key(pygame.KEYDOWN, pygame.K_d)], 'diagonal'),
            ('release and land', 0.9, [key(pygame.KEYUP, pygame.K_SPACE), key(pygame.KEYUP, pygame.K_d)], 'grounded'),
        ]
        self.index = -1
        self.started = None
        self.start_view = None
        self.results = []
        self.driver = None

    def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        super().draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
        if self.driver is None:
            self.driver = pygame.display.get_driver()
            if self.driver != 'cocoa':
                raise RuntimeError(f'Expected macOS Cocoa; got {self.driver}')
        if self.index < 0:
            self.begin_stage(player)
            return
        if monotonic() - self.started < self.stages[self.index][1]:
            return
        label, _, _, expected = self.stages[self.index]
        passed = (
            (expected == 'grounded' and player.grounded and player.y == PLAYER_SPAWN[1] and player.vy == 0)
            or (expected == 'rising' and not player.grounded and player.y < PLAYER_SPAWN[1] and player.vy < 0)
            or (expected == 'no reset' and player.vy > self.start_view.vy and not player.grounded)
            or (expected == 'diagonal' and player.x > self.start_view.x and player.y < PLAYER_SPAWN[1] and player.vy < 0)
        )
        self.results.append({'stage': label, 'x': player.x, 'y': player.y,
                             'vy': player.vy, 'grounded': player.grounded, 'input_focused': self.manager.focused, 'passed': passed})
        print(json.dumps(self.results[-1]), flush=True)
        if expected == 'diagonal':
            pygame.image.save(screen, 'docs/screenshots/milestone-4-jump.png')
        self.begin_stage(player)

    def begin_stage(self, player):
        self.index += 1
        if self.index == len(self.stages):
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            return
        self.started = monotonic()
        self.start_view = player
        for event in self.stages[self.index][2]:
            pygame.event.post(event)


def main():
    manager = InputManager()
    probe = JumpProbe(manager)
    Game(probe, manager).run()
    report = {'driver': probe.driver, 'physical_input_tested': False,
              'clean_exit': not pygame.display.get_init(), 'stages': probe.results}
    Path('docs/testing/milestone-4-native-results.json').write_text(json.dumps(report, indent=2)+'\n')
    assert len(probe.results) == 7 and all(r['passed'] for r in probe.results)
    assert report['clean_exit']
    print('All 7 native scripted jump stages passed; display released.', flush=True)


if __name__ == '__main__':
    main()
