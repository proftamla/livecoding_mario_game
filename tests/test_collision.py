"""Behavioral collision checks: crossed faces, support, sides and undersides."""

from itertools import permutations

import pytest

from src.entities.player import Player
from src.game.config import FIXED_DT, GROUND_Y
from src.game.game import Game
from src.levels.definition import DEFAULT_LEVEL
from src.levels.level import Level
from src.systems.collision import CollisionManager
from src.systems.geometry import AABB
from src.systems.input_frame import InputFrame
from src.systems.physics import PhysicsSystem
from src.ui.renderer import Renderer

SOLIDS = tuple(p.bounds for p in DEFAULT_LEVEL.platforms)


def body(player):
    return AABB(player.x, player.y, player.width, player.height)


def test_fast_fall_lands_on_thin_raised_platform_before_ground():
    player = Player(x=200, y=100, vy=900, grounded=False)
    PhysicsSystem().step_player(player, 0.5, SOLIDS)
    assert player.y == 270
    assert player.grounded and player.vy == 0
    assert not any(body(player).overlaps(solid) for solid in SOLIDS)


def test_platform_support_is_stable_and_jump_is_available():
    player = Player(x=200, y=270)
    physics = PhysicsSystem()
    for _ in range(240):
        physics.step_player(player, FIXED_DT, SOLIDS)
        assert player.y == 270 and player.grounded and player.vy == 0
    assert player.request_jump()
    physics.step_player(player, FIXED_DT, SOLIDS)
    assert player.y < 270 and not player.grounded


def test_walk_off_edge_falls_then_lands_on_ground():
    player = Player(x=319, y=270)
    physics = PhysicsSystem()
    physics.step_player(player, FIXED_DT, SOLIDS, horizontal=1)
    assert player.x > 320 and player.y > 270 and not player.grounded
    for _ in range(120):
        physics.step_player(player, FIXED_DT, SOLIDS)
    assert player.y + player.height == GROUND_Y and player.grounded


def test_touching_platform_edge_without_overlap_is_not_support():
    player = Player(x=320, y=270)
    PhysicsSystem().step_player(player, FIXED_DT, SOLIDS)
    assert not player.grounded and player.y > 270


@pytest.mark.parametrize('start,direction,expected', [(260, 1, 260), (320, -1, 320)])
def test_side_contact_blocks_motion_and_zeroes_horizontal_velocity(start, direction, expected):
    player = Player(x=start, y=240, grounded=False)
    wall = AABB(300, 200, 20, 140)
    PhysicsSystem().step_player(player, FIXED_DT, (wall,), horizontal=direction)
    assert player.x == expected and player.vx == 0
    assert not body(player).overlaps(wall)


def test_head_impact_stops_upward_motion_without_marking_grounded():
    player = Player(x=200)
    player.request_jump()
    PhysicsSystem().step_player(player, 0.1, SOLIDS)
    assert player.y == 344 and player.vy == 0 and not player.grounded
    assert not any(body(player).overlaps(solid) for solid in SOLIDS)


@pytest.mark.parametrize('axis,start,delta,expected', [
    ('x', (100, 210), 500, 260),
    ('x', (500, 210), -500, 301),
    ('y', (200, 100), 500, 144),
    ('y', (200, 300), -500, 201),
])
def test_thin_solids_cannot_be_skipped_in_either_direction(axis, start, delta, expected):
    player = Player(x=start[0], y=start[1], grounded=False)
    solid = AABB(300, 200, 1, 100) if axis == 'x' else AABB(180, 200, 100, 1)
    assert CollisionManager().move_and_resolve(player, (solid,), axis, delta)
    assert (player.x if axis == 'x' else player.y) == expected
    assert not body(player).overlaps(solid)


@pytest.mark.parametrize('solids', list(permutations((AABB(0, 200, 300, 10), AABB(0, 300, 300, 10)))))
def test_nearest_crossed_face_is_independent_of_solid_order(solids):
    player = Player(x=100, y=0, grounded=False)
    CollisionManager().move_and_resolve(player, solids, 'y', 500)
    assert player.y == 144


def test_standing_on_top_does_not_block_horizontal_walking():
    player = Player(x=200, y=270)
    assert not CollisionManager().move_and_resolve(player, SOLIDS, 'x', 20)
    assert player.x == 220


def test_non_overlapping_solids_do_not_block_falling():
    player = Player(x=400, y=100, grounded=False)
    assert not CollisionManager().move_and_resolve(player, (AABB(160, 326, 160, 18),), 'y', 300)
    assert player.y == 400


def test_authored_platform_is_reachable_using_normal_game_updates():
    game = Game(Renderer())
    for _ in range(64):
        game.process_frame(FIXED_DT, input_frame=InputFrame(horizontal=1))
    assert game.player.x == 620
    for step in range(72):
        game.process_frame(FIXED_DT, input_frame=InputFrame(horizontal=1, jump_pressed=(step == 0)))
        assert not any(body(game.player).overlaps(solid) for solid in game.level.solids)
    assert game.player.y == 270 and game.player.grounded
    assert 640 < game.player.x < 840


def test_levels_have_fresh_players_and_spawn_clear_of_solids():
    first, second = Level.from_definition(), Level.from_definition()
    first.player.x = 100
    assert second.player.x == DEFAULT_LEVEL.spawn[0]
    assert not any(body(second.player).overlaps(solid) for solid in second.solids)


def test_wall_floor_corner_resolves_both_axes_without_penetration():
    player = Player(x=100, y=100, grounded=False)
    solids = (AABB(200, 0, 20, 400), AABB(0, 200, 400, 20))
    PhysicsSystem().step_player(player, 1.0, solids, horizontal=1)
    assert (player.x, player.y) == (160, 144)
    assert player.vx == player.vy == 0 and player.grounded
    assert not any(body(player).overlaps(solid) for solid in solids)


@pytest.mark.parametrize('solids', list(permutations((AABB(0, 200, 300, 10), AABB(0, 300, 300, 10)))))
def test_nearest_underside_wins_independent_of_solid_order(solids):
    player = Player(x=100, y=400, grounded=False)
    CollisionManager().move_and_resolve(player, solids, 'y', -500)
    assert player.y == 310


def test_fractional_floor_contact_remains_stable_despite_roundoff():
    floor = AABB(0, 0.2, 500, 20)
    player = Player(x=100, y=floor.y - 56)
    for _ in range(10):
        PhysicsSystem().step_player(player, FIXED_DT, (floor,))
        assert player.y == floor.y - player.height
        assert player.grounded and player.vy == 0

    PhysicsSystem().step_player(player, FIXED_DT, (floor,), horizontal=1)
    assert player.x > 100 and player.y == floor.y - player.height
    assert not body(player).overlaps(floor)


def test_level_builds_independent_players_from_immutable_blueprint():
    first, second = Level.from_definition(), Level.from_definition()
    first.player.x = 100
    assert second.player.x == 460 and second.player.grounded
    assert first.platforms is second.platforms


def test_unsupported_authored_spawn_cannot_jump():
    from src.levels.definition import LevelDefinition

    level = Level.from_definition(LevelDefinition((100, 100), DEFAULT_LEVEL.platforms))
    assert not level.player.grounded
    assert not level.player.request_jump()


def test_overlapping_authored_spawn_is_rejected():
    from src.levels.definition import LevelDefinition

    with pytest.raises(ValueError, match='spawn'):
        Level.from_definition(LevelDefinition((200, 320), DEFAULT_LEVEL.platforms))
