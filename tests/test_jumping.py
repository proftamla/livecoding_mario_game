"""Jump/gravity behavior without a display, including input-edge buffering."""

import pytest

from src.entities.player import Player
from src.levels.definition import GROUND_AND_WALLS

SOLIDS = tuple(p.bounds for p in GROUND_AND_WALLS)
from src.game.config import FIXED_DT, GROUND_Y, JUMP_SPEED, MAX_FALL_SPEED, PLAYER_SPAWN
from src.game.game import Game
from src.systems.input_frame import InputFrame
from src.systems.physics import PhysicsSystem
from src.ui.renderer import Renderer


def test_jump_requires_grounding_and_airborne_attempt_cannot_reset_velocity():
    player = Player()
    assert player.request_jump()
    assert player.vy == -JUMP_SPEED
    assert not player.grounded
    player.vy = -123.0
    assert not player.request_jump()
    assert player.vy == -123.0


def test_unsupported_player_accelerates_downward():
    player = Player(y=100, grounded=False)
    physics = PhysicsSystem()
    physics.step_player(player, FIXED_DT, SOLIDS)
    first_speed = player.vy
    first_y = player.y
    physics.step_player(player, FIXED_DT, SOLIDS)
    assert player.vy > first_speed > 0
    assert player.y > first_y > 100
    assert not player.grounded


def test_falling_speed_is_capped():
    player = Player(y=-10000, vy=MAX_FALL_SPEED - 1, grounded=False)
    PhysicsSystem().step_player(player, FIXED_DT, SOLIDS)
    assert player.vy == MAX_FALL_SPEED


def test_jump_rises_falls_lands_and_stays_stable():
    player = Player()
    physics = PhysicsSystem()
    start_y = player.y
    player.request_jump()
    positions = []
    falling = False
    for _ in range(240):
        physics.step_player(player, FIXED_DT, SOLIDS)
        positions.append(player.y)
        falling |= player.vy > 0
        assert player.y + player.height <= GROUND_Y
    assert 80 < start_y - min(positions) < 110
    assert falling
    assert player.grounded and player.y == start_y and player.vy == 0
    assert positions[-60:] == [start_y] * 60


def test_fast_downward_crossing_lands_without_sinking():
    player = Player(y=GROUND_Y - 80, vy=MAX_FALL_SPEED, grounded=False)
    PhysicsSystem().step_player(player, 0.1, SOLIDS)
    assert player.y + player.height == GROUND_Y
    assert player.vy == 0 and player.grounded


def test_jump_edge_survives_frames_without_updates():
    game = Game(Renderer())
    game.process_frame(0, input_frame=InputFrame(jump_pressed=True))
    game.process_frame(0, input_frame=InputFrame())
    assert game.pending_jump and game.player.grounded
    game.process_frame(FIXED_DT, input_frame=InputFrame())
    assert not game.pending_jump
    assert game.player.y < PLAYER_SPAWN[1] and game.player.vy < 0


def test_airborne_edge_is_discarded_even_if_landing_in_same_catchup_frame():
    game = Game(Renderer())
    game.player.y -= 0.01
    game.player.grounded = False
    game.process_frame(0.1, input_frame=InputFrame(jump_pressed=True))
    assert not game.pending_jump
    assert game.player.grounded and game.player.y == PLAYER_SPAWN[1]


def test_focus_loss_clears_a_buffered_jump():
    game = Game(Renderer())
    game.process_frame(0, input_frame=InputFrame(jump_pressed=True))
    game.process_frame(FIXED_DT, input_frame=InputFrame(focus_lost=True))
    assert not game.pending_jump and game.player.grounded


@pytest.mark.parametrize('render_rate', [30, 60, 144])
def test_midflight_state_is_independent_of_render_rate(render_rate):
    game = Game(Renderer())
    for frame in range(render_rate // 2):
        game.process_frame(1 / render_rate, input_frame=InputFrame(
            horizontal=1, jump_pressed=(frame == 0)))
    assert game.stats.update_count == 60
    assert game.player.x == pytest.approx(PLAYER_SPAWN[0] + 150)
    assert game.player.y == pytest.approx(278.75)
    assert game.player.vy == pytest.approx(300)
    assert not game.player.grounded
