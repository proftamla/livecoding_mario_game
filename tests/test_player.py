"""Player behavior and fixed-step integration without a visible window."""

import pytest

from src.entities.player import Player
from src.levels.definition import GROUND_AND_WALLS
from src.systems.physics import PhysicsSystem

SOLIDS = tuple(p.bounds for p in GROUND_AND_WALLS)
from src.game.config import PLAYER_SPEED, WINDOW_SIZE
from src.game.game import Game
from src.systems.input_frame import InputFrame
from src.ui.renderer import Renderer


@pytest.mark.parametrize('direction', [-1, 1])
def test_horizontal_motion_uses_elapsed_seconds_and_keeps_y_fixed(direction):
    player = Player()
    x, y = player.x, player.y
    PhysicsSystem().step_player(player, 0.5, SOLIDS, direction)
    assert player.x == pytest.approx(x + direction * PLAYER_SPEED * 0.5)
    assert player.y == y
    assert player.vx == direction * PLAYER_SPEED


def test_release_stops_movement_without_coasting():
    player = Player()
    PhysicsSystem().step_player(player, 0.1, SOLIDS, 1)
    x = player.x
    PhysicsSystem().step_player(player, 0.5, SOLIDS, 0)
    assert player.x == x
    assert player.vx == 0


@pytest.mark.parametrize('direction', [-1, 1])
def test_entire_body_stays_inside_boundary_and_can_move_away(direction):
    player = Player()
    PhysicsSystem().step_player(player, 10, SOLIDS, direction)
    assert player.x == (0 if direction == -1 else WINDOW_SIZE[0] - player.width)
    assert player.vx == 0
    boundary = player.x
    PhysicsSystem().step_player(player, 0.1, SOLIDS, -direction)
    assert player.x == pytest.approx(boundary - direction * PLAYER_SPEED * 0.1)


@pytest.mark.parametrize('render_rate', [30, 60, 144])
def test_game_moves_same_distance_at_different_render_rates(render_rate):
    game = Game(Renderer())
    x = game.player.x
    for _ in range(render_rate):
        game.process_frame(1 / render_rate, input_frame=InputFrame(horizontal=1))
    assert game.player.x - x == pytest.approx(PLAYER_SPEED)
    assert game.stats.update_count == 120


def test_stall_caps_player_displacement_and_release_does_not_carry_input():
    game = Game(Renderer())
    x = game.player.x
    game.process_frame(5, input_frame=InputFrame(horizontal=1))
    assert game.player.x - x == pytest.approx(PLAYER_SPEED * 0.1)
    x = game.player.x
    game.process_frame(1 / 60, input_frame=InputFrame())
    assert game.player.x == x
    assert game.player.vx == 0
