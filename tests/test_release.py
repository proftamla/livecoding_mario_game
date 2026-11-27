"""Final lifecycle acceptance: all-state exit and repeated fresh runs."""
import pygame
import pytest
from src.game.config import FIXED_DT, FALL_Y
from src.game.game import Game
from src.game.state import GameState
from src.ui.renderer import Renderer


@pytest.mark.parametrize('state',list(GameState))
@pytest.mark.parametrize('exit_kind',[pygame.QUIT,pygame.KEYDOWN])
def test_exit_releases_resources_in_every_state(state,exit_kind):
    class Probe(Renderer):
        def __init__(self):
            super().__init__()
            self.game = None
            self.frames = 0

        def draw(self,*args):
            super().draw(*args)
            self.frames += 1
            self.game.state = state
            pygame.event.post(pygame.event.Event(exit_kind,key=pygame.K_ESCAPE))

    probe = Probe()
    probe.game = Game(probe)
    probe.game.run()
    assert probe.frames == 1
    assert not pygame.display.get_init() and not pygame.font.get_init()


def test_ten_consecutive_restarts_replace_all_mutable_run_state():
    game = Game(Renderer())
    for _ in range(10):
        old = game.level
        game.player.health = 1
        game.player.y = FALL_Y
        game.update(FIXED_DT)
        assert game.state is GameState.GAME_OVER
        game.level.score = 20
        game.level.coins = ()
        assert game.restart()
        assert game.level is not old
        assert game.player.health == 3 and game.level.score == 0
        assert len(game.level.coins) == 4 and len(game.level.enemies) == 1
        assert not game.level.projectiles and game.level.fire_cooldown == 0
