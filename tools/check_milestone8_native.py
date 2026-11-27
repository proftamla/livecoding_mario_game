"""Native health/contact/fall check using scripted SDL input, no teleports."""
import json
from pathlib import Path
from time import monotonic
import pygame
from src.game.config import PLAYER_SPAWN
from src.game.game import Game
from src.ui.renderer import Renderer


class HealthProbe(Renderer):
    def __init__(self):
        super().__init__()
        self.stage = 0
        self.started = monotonic()
        self.results = []
        self.driver = None
        self.previous_score = 0

    def post(self, kind, key):
        pygame.event.post(pygame.event.Event(kind, key=key))

    def record(self, name, player, score):
        self.results.append(dict(stage=name, health=player.health, immunity=player.immunity_remaining,
                                 score=score, x=player.x, y=player.y, passed=True))

    def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        super().draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
        self.driver = pygame.display.get_driver()
        assert self.driver == 'cocoa'
        if monotonic() - self.started > 15:
            raise AssertionError(f'Health stage timeout: {self.stage}')
        if self.stage == 0:
            assert player.health == 3
            self.record('initial health', player, score)
            self.post(pygame.KEYDOWN, pygame.K_d)
            self.stage = 1
        elif self.stage == 1 and player.health == 2:
            assert player.immunity_remaining > 0
            self.record('enemy contact removes one point', player, score)
            self.post(pygame.KEYUP, pygame.K_d)
            self.hit_time = monotonic()
            pygame.image.save(screen, 'docs/screenshots/milestone-8-health.png')
            self.stage = 2
        elif self.stage == 2:
            assert player.health == 2
            if monotonic() - self.hit_time >= .2:
                assert player.immunity_remaining > 0
                self.record('contact immunity active', player, score)
                self.post(pygame.KEYDOWN, pygame.K_a)
                self.stage = 3
        elif self.stage == 3:
            if player.health == 1:
                assert abs(player.x - PLAYER_SPAWN[0]) < 8 and player.y == PLAYER_SPAWN[1]
                assert player.immunity_remaining > .9
                assert score == self.previous_score and score >= 10
                self.record('left pit respawn preserves score', player, score)
                self.post(pygame.KEYUP, pygame.K_a)
                self.stage = 4
        elif self.stage == 4 and player.immunity_remaining == 0:
            assert player.health == 1
            self.record('immunity expires without more damage', player, score)
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            self.stage = 5
        self.previous_score = score


def main():
    probe = HealthProbe()
    Game(probe).run()
    report = dict(driver=probe.driver, physical_input_tested=False, fixtures_used=False,
                  stages=probe.results, clean_exit=not pygame.display.get_init())
    Path('docs/testing/milestone-8-native-results.json').write_text(json.dumps(report, indent=2)+'\n')
    assert len(probe.results) == 5 and report['clean_exit']
    print(json.dumps(report, indent=2), flush=True)


if __name__ == '__main__':
    main()
