"""Native F input, shots, enemy defeat, victory and reset; no teleports."""
import json
from pathlib import Path
from time import monotonic
import pygame
from src.game.config import PLAYER_SPAWN
from src.game.game import Game
from src.game.state import GameState
from src.ui.renderer import Renderer


class PolishProbe(Renderer):
    def __init__(self):
        super().__init__()
        self.game = None
        self.stage = -2
        self.started = monotonic()
        self.results = []
        self.driver = None
        self.spawned = []

    def post(self, kind, key):
        pygame.event.post(pygame.event.Event(kind, key=key))

    def record(self, name, player, score, enemies, projectiles):
        self.results.append(dict(stage=name, health=player.health, score=score,
                                 enemies=len(enemies), projectiles=len(projectiles), passed=True))
        print(json.dumps(self.results[-1]),flush=True)

    def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        super().draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
        self.driver = pygame.display.get_driver()
        assert self.driver == 'cocoa'
        if monotonic() - self.started > 25:
            raise AssertionError(f'Projectile stage timeout: {self.stage}; x={player.x}, y={player.y}, health={player.health}, state={state}, input={self.game.input}, focused={self.game.input_manager.focused}')
        if self.stage == -2 and monotonic() - self.started >= .3:
            pygame.image.save(screen,'docs/screenshots/milestone-12-meadow.png')
            self.post(pygame.KEYDOWN,pygame.K_SPACE)
            self.stage = -1
        elif self.stage == -1:
            if not player.grounded and player.y < 330 and not hasattr(self,'jump_captured'):
                self.jump_captured = True
                self.record('animated jump pose in native scene',player,score,enemies,projectiles)
                pygame.image.save(screen,'docs/screenshots/milestone-12-jump.png')
            if player.grounded and hasattr(self,'jump_captured'):
                self.record('jump lands on unchanged ground',player,score,enemies,projectiles)
                self.post(pygame.KEYUP,pygame.K_SPACE)
                self.stage = 0
        elif self.stage == 0 and monotonic() - self.started >= .3:
            assert self.game.input_manager.focused
            self.post(pygame.KEYDOWN, pygame.K_f)
            self.stage = 1
        elif self.stage == 1 and self.spawned:
            assert self.spawned[0][1] > 0
            self.record('F fires right-facing projectile', player, score, enemies, projectiles)
            self.stage = 2
        elif self.stage == 2 and not enemies:
            assert not projectiles and score == 0 and player.health == 3
            self.record('first hit removes enemy without points', player, score, enemies, projectiles)
            self.killed_at = monotonic()
            self.stage = 3
        elif self.stage == 3 and monotonic() - self.killed_at > .35:
            assert not projectiles
            self.record('held F does not autofire', player, score, enemies, projectiles)
            self.post(pygame.KEYUP,pygame.K_f)
            self.post(pygame.KEYDOWN,pygame.K_a)
            self.stage = 4
        elif self.stage == 4 and player.facing == -1:
            self.post(pygame.KEYUP,pygame.K_a)
            self.post(pygame.KEYDOWN,pygame.K_f)
            self.stage = 5
        elif self.stage == 5 and projectiles:
            assert self.game.level.projectiles[0].vx < 0
            self.record('fresh F fires left after turning', player, score, enemies, projectiles)
            pygame.image.save(screen,'docs/screenshots/milestone-12-projectile.png')
            self.post(pygame.KEYUP,pygame.K_f)
            self.stage = 6
        elif self.stage == 6 and not projectiles:
            self.record('unused shot removed at boundary or lifetime', player, score, enemies, projectiles)
            self.post(pygame.KEYDOWN,pygame.K_d)
            self.stage = 7
        elif self.stage == 7 and state is GameState.WON:
            assert player.health == 3
            self.record('victory retained after enemy defeat', player, score, enemies, projectiles)
            pygame.image.save(screen,'docs/screenshots/milestone-12-victory.png')
            self.post(pygame.KEYUP,pygame.K_d)
            self.post(pygame.KEYDOWN,pygame.K_r)
            self.stage = 8
        elif self.stage == 8:
            assert state is GameState.PLAYING and player.health == 3
            assert (player.x,player.y) == PLAYER_SPAWN and player.facing == 1
            assert len(enemies) == 1 and score == 0 and len(coins) == 4
            assert not projectiles and self.game.level.fire_cooldown == 0
            self.record('restart restores enemy and clears shooting state', player, score, enemies, projectiles)
            self.post(pygame.KEYDOWN,pygame.K_a)
            self.stage = 9
        elif self.stage == 9 and state is GameState.GAME_OVER:
            assert player.health == 0
            self.record('polished game-over card after three falls',player,score,enemies,projectiles)
            pygame.image.save(screen,'docs/screenshots/milestone-12-game-over.png')
            self.post(pygame.KEYUP,pygame.K_a)
            self.post(pygame.KEYDOWN,pygame.K_r)
            self.stage = 10
        elif self.stage == 10:
            assert state is GameState.PLAYING and player.health == 3
            assert score == 0 and len(coins) == 4 and len(enemies) == 1 and not projectiles
            self.record('restart from game over restores illustrated scene',player,score,enemies,projectiles)
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            self.stage = 11


def main():
    probe = PolishProbe()
    probe.game = Game(probe)
    fire = probe.game.projectiles.try_fire
    def observe_fire(level):
        fired = fire(level)
        if fired:
            shot = level.projectiles[-1]
            probe.spawned.append((shot.bounds, shot.vx))
        return fired
    probe.game.projectiles.try_fire = observe_fire
    probe.game.run()
    report = dict(driver=probe.driver, physical_input_tested=False, fixtures_used=False,
                  stages=probe.results, clean_exit=not pygame.display.get_init())
    Path('docs/testing/milestone-12-native-results.json').write_text(json.dumps(report,indent=2)+'\n')
    assert len(probe.results) == 11 and report['clean_exit']
    print(json.dumps(report,indent=2),flush=True)


if __name__ == '__main__':
    main()
