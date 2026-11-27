"""FR-013 winning trigger and FR-012 restart from victory."""
import pygame
import pytest
from src.entities.coin import Coin
from src.entities.enemy import Enemy, EnemyDefinition
from src.entities.goal import Goal
from src.game.config import FIXED_DT, FALL_Y, PLAYER_SPAWN
from src.game.game import Game
from src.game.state import GameState
from src.levels.definition import LevelDefinition, GROUND_AND_WALLS
from src.levels.level import Level
from src.systems.geometry import AABB
from src.systems.input_frame import InputFrame
from src.ui.renderer import Renderer


def near_goal():
    game = Game(Renderer())
    game.level.goal = Goal(AABB(470, 350, 40, 56))
    return game


def test_goal_overlap_wins_without_collecting_all_coins():
    game = near_goal()
    game.update(FIXED_DT)
    assert game.state is GameState.WON
    assert game.level.score == 0 and len(game.level.coins) == 4


@pytest.mark.parametrize('bounds', [AABB(500, 350, 40, 56), AABB(460, 270, 40, 80), AABB(700, 350, 40, 56)])
def test_goal_tangency_and_distance_do_not_win(bounds):
    game = near_goal()
    game.level.goal = Goal(bounds)
    game.update(FIXED_DT)
    assert game.state is GameState.PLAYING


def test_level_without_goal_can_still_run():
    game = Game(Renderer())
    game.level = Level.from_definition(LevelDefinition(PLAYER_SPAWN, GROUND_AND_WALLS))
    game.update(FIXED_DT)
    assert game.state is GameState.PLAYING


@pytest.mark.parametrize('health,expected', [(1, GameState.GAME_OVER), (2, GameState.WON)])
def test_damage_precedes_goal_with_lethal_damage_priority(health, expected):
    game = near_goal()
    game.player.health = health
    definition = EnemyDefinition(x=460, y=374, patrol_min=400, patrol_max=600)
    game.level.enemies = (Enemy.from_definition(definition),)
    game.update(FIXED_DT)
    assert game.player.health == health - 1
    assert game.state is expected


def test_coin_is_collected_before_victory():
    game = near_goal()
    game.level.coins = (Coin(AABB(470, 370, 20, 24)),)
    game.update(FIXED_DT)
    assert game.state is GameState.WON and game.level.score == 10
    assert not game.level.coins


def test_fall_respawn_skips_goal_trigger_for_that_step():
    game = near_goal()
    game.player.y = FALL_Y
    game.update(FIXED_DT)
    assert game.player.health == 2 and game.state is GameState.PLAYING
    assert (game.player.x, game.player.y) == PLAYER_SPAWN
    game.update(FIXED_DT)
    assert game.state is GameState.WON


def test_victory_freezes_all_gameplay_and_discards_catchup_time():
    game = near_goal()
    game.process_frame(.1)
    assert game.stats.update_count == 1
    before = (game.player.snapshot(), tuple(e.snapshot() for e in game.level.enemies),
              game.level.coins, game.level.score, game.stats.update_count)
    for _ in range(30):
        game.process_frame(.1, input_frame=InputFrame(horizontal=1, jump_pressed=True))
        game.update(FIXED_DT)
    after = (game.player.snapshot(), tuple(e.snapshot() for e in game.level.enemies),
             game.level.coins, game.level.score, game.stats.update_count)
    assert before == after
    assert game.timer.accumulator == 0 and not game.pending_jump


def test_r_after_victory_restores_all_run_state_and_goal():
    game = near_goal()
    game.level.score = 30
    game.level.coins = ()
    game.player.health = 2
    game.update(FIXED_DT)
    old_level = game.level
    assert game.state is GameState.WON
    game.input_manager.held_keys = {pygame.K_d, pygame.K_SPACE}
    game.process_frame(5, input_frame=InputFrame(restart_pressed=True, horizontal=1, jump_pressed=True))
    assert game.state is GameState.PLAYING and game.level is not old_level
    assert (game.player.x, game.player.y) == PLAYER_SPAWN
    assert game.player.health == 3 and game.player.immunity_remaining == 0
    assert game.player.vx == game.player.vy == 0
    assert game.level.score == 0 and len(game.level.coins) == 4
    assert game.level.enemies[0].x == 560 and game.level.enemies[0].direction == 1
    assert game.level.goal.bounds == AABB(880, 326, 40, 80)
    assert not game.input_manager.held_keys and not game.pending_jump
    assert game.stats.update_count == 0 and game.timer.accumulator == 0


def test_default_exit_reachable_alive_through_normal_movement():
    game = Game(Renderer())
    game.input = InputFrame(horizontal=1)
    for _ in range(240):
        game.update(FIXED_DT)
        if game.state is GameState.WON:
            break
    assert game.state is GameState.WON and game.player.health > 0
    assert game.player.bounds.overlaps(game.level.goal.bounds)
    assert len(game.level.coins) > 0


def test_real_event_loop_r_restarts_from_victory_and_exits():
    class Probe(Renderer):
        def __init__(self):
            super().__init__()
            self.game = None
            self.states = []

        def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
            super().draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
            self.states.append(state)
            if len(self.states) == 1:
                self.game.level.goal = Goal(AABB(470, 350, 40, 56))
            elif len(self.states) == 2:
                assert state is GameState.WON
                pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_r))
            else:
                assert state is GameState.PLAYING and player.health == 3
                pygame.event.post(pygame.event.Event(pygame.QUIT))

    probe = Probe()
    probe.game = Game(probe)
    probe.game.run()
    assert probe.states == [GameState.PLAYING, GameState.WON, GameState.PLAYING]
    assert not pygame.display.get_init()
