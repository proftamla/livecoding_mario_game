"""FR-011/012 terminal state, fresh-run reset and input/lifecycle integration."""
import pygame
import pytest
from src.entities.enemy import Enemy, EnemyDefinition
from src.game.config import FIXED_DT, FALL_Y, PLAYER_SPAWN
from src.game.game import Game
from src.game.state import GameState
from src.systems.input_frame import InputFrame
from src.systems.input_manager import InputManager
from src.ui.renderer import Renderer


def game_over(cause='enemy'):
    game = Game(Renderer())
    game.player.health = 1
    if cause == 'fall':
        game.player.y = FALL_Y
    else:
        definition = EnemyDefinition(x=460, y=374, patrol_min=400, patrol_max=600)
        game.level.enemies = (Enemy.from_definition(definition),)
    game.update(FIXED_DT)
    return game


@pytest.mark.parametrize('cause', ['enemy', 'fall'])
def test_lethal_damage_enters_game_over_immediately(cause):
    game = game_over(cause)
    assert game.player.health == 0 and game.state is GameState.GAME_OVER
    assert not game.pending_jump


@pytest.mark.parametrize('cause', ['enemy', 'fall'])
def test_terminal_state_freezes_all_gameplay_but_frames_continue(cause):
    game = game_over(cause)
    before = (game.player.snapshot(), tuple(e.snapshot() for e in game.level.enemies),
              game.level.coins, game.level.score, game.stats.update_count)
    frames = game.stats.frame_count
    for _ in range(120):
        game.process_frame(.1, input_frame=InputFrame(horizontal=1, jump_pressed=True))
        game.update(FIXED_DT)  # Direct callers cannot bypass the terminal gate.
    after = (game.player.snapshot(), tuple(e.snapshot() for e in game.level.enemies),
             game.level.coins, game.level.score, game.stats.update_count)
    assert after == before
    assert game.stats.frame_count == frames + 120
    assert game.timer.accumulator == 0 and not game.pending_jump


def test_catchup_frame_stops_gameplay_at_first_lethal_step():
    game = Game(Renderer())
    game.player.health = 1
    game.player.y = FALL_Y
    game.process_frame(.1)
    assert game.state is GameState.GAME_OVER
    assert game.stats.update_count == 1
    assert game.timer.accumulator == 0


def test_restart_replaces_all_run_state_and_discards_old_frame_input_time():
    game = game_over()
    old_level = game.level
    game.level.score = 30
    game.level.coins = ()
    game.level.enemies[0].step(.1)
    game.pending_jump = True
    game.timer.accumulator = .004
    game.input_manager.held_keys = {pygame.K_d, pygame.K_SPACE, pygame.K_r}
    game.process_frame(5, input_frame=InputFrame(horizontal=1, jump_pressed=True, restart_pressed=True))
    assert game.level is not old_level
    assert game.state is GameState.PLAYING
    assert game.player.health == 3 and game.player.immunity_remaining == 0
    assert (game.player.x, game.player.y) == PLAYER_SPAWN
    assert game.player.vx == game.player.vy == 0 and game.player.grounded
    assert game.level.score == 0 and len(game.level.coins) == 4
    assert game.level.enemies[0].x == 560 and game.level.enemies[0].direction == 1
    assert not game.input_manager.held_keys and not game.pending_jump
    assert game.input == InputFrame() and game.timer.accumulator == 0
    assert game.stats.frame_count == game.stats.update_count == 0
    game.process_frame(FIXED_DT)
    assert game.player.x == PLAYER_SPAWN[0] and game.player.grounded
    assert old_level.score == 30 and old_level.player.health == 0


def test_restart_is_ignored_while_playing():
    game = Game(Renderer())
    game.level.score = 10
    level = game.level
    assert not game.restart()
    game.process_frame(FIXED_DT, input_frame=InputFrame(restart_pressed=True))
    assert game.level is level and game.level.score == 10
    assert game.stats.update_count == 1


def test_repeated_death_restart_cycles_restore_fresh_values():
    game = Game(Renderer())
    for _ in range(5):
        game.player.health = 1
        game.player.y = FALL_Y
        game.process_frame(FIXED_DT)
        assert game.state is GameState.GAME_OVER
        assert game.restart()
        assert game.player.health == 3 and len(game.level.coins) == 4


@pytest.fixture
def manager():
    pygame.display.init()
    pygame.display.set_mode((1, 1))
    pygame.event.clear()
    yield InputManager()
    pygame.quit()


def post(kind, **values):
    pygame.event.post(pygame.event.Event(kind, **values))


def test_r_is_fresh_press_edge_and_repeat_does_not_restart(manager):
    post(pygame.KEYDOWN, key=pygame.K_r, repeat=True)
    assert not manager.poll().restart_pressed
    post(pygame.KEYUP, key=pygame.K_r)
    post(pygame.KEYDOWN, key=pygame.K_r)
    assert manager.poll().restart_pressed
    assert not manager.poll().restart_pressed
    post(pygame.KEYDOWN, key=pygame.K_r, repeat=True)
    assert not manager.poll().restart_pressed
    post(pygame.KEYUP, key=pygame.K_r)
    post(pygame.KEYDOWN, key=pygame.K_r)
    assert manager.poll().restart_pressed


def test_focus_loss_cancels_restart_and_unfocused_r_is_ignored(manager):
    post(pygame.KEYDOWN, key=pygame.K_r)
    post(pygame.WINDOWFOCUSLOST)
    assert not manager.poll().restart_pressed
    post(pygame.KEYDOWN, key=pygame.K_r)
    assert not manager.poll().restart_pressed
    post(pygame.WINDOWFOCUSGAINED)
    post(pygame.KEYDOWN, key=pygame.K_r)
    assert manager.poll().restart_pressed


def test_terminal_render_and_r_restart_use_real_event_loop(monkeypatch):
    class Probe(Renderer):
        def __init__(self):
            super().__init__()
            self.game = None
            self.stage = 0
            self.states = []

        def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
            super().draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
            self.states.append(state)
            if self.stage == 0:
                self.game.player.health = 1
                self.game.player.y = FALL_Y
            elif self.stage == 1:
                assert state is GameState.GAME_OVER
                post(pygame.KEYDOWN, key=pygame.K_r)
            else:
                assert state is GameState.PLAYING and player.health == 3
                assert score == 0 and len(coins) == 4
                post(pygame.QUIT)
            self.stage += 1

    probe = Probe()
    game = Game(probe)
    probe.game = game
    game.run()
    assert probe.states == [GameState.PLAYING, GameState.GAME_OVER, GameState.PLAYING]
    assert not pygame.display.get_init()


def test_quit_takes_priority_over_restart_in_terminal_loop(monkeypatch):
    class Probe(Renderer):
        def __init__(self):
            super().__init__()
            self.game = None
            self.stage = 0

        def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
            if self.stage == 0:
                self.game.player.health = 1
                self.game.player.y = FALL_Y
            else:
                assert state is GameState.GAME_OVER
                post(pygame.KEYDOWN, key=pygame.K_r)
                post(pygame.QUIT)
            self.stage += 1

    probe = Probe()
    game = Game(probe)
    probe.game = game
    game.run()
    assert game.state is GameState.GAME_OVER and probe.stage == 2
    assert not pygame.display.get_init()


def test_os_repeat_after_restart_cannot_revive_held_controls(manager):
    game = game_over()
    game.input_manager = manager
    manager.held_keys = {pygame.K_d, pygame.K_SPACE, pygame.K_r}
    assert game.restart()
    for key in (pygame.K_d, pygame.K_SPACE, pygame.K_r):
        post(pygame.KEYDOWN, key=key, repeat=True)
    frame = manager.poll()
    assert frame.horizontal == 0 and not frame.jump_pressed and not frame.restart_pressed
    post(pygame.KEYDOWN, key=pygame.K_d)
    assert manager.poll().horizontal == 1
