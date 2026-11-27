"""FR-008 patrol tests and current milestone regression integration."""
import pytest
from src.entities.enemy import Enemy, EnemyDefinition
from src.game.config import FIXED_DT
from src.game.game import Game
from src.levels.definition import DEFAULT_LEVEL
from src.levels.level import Level
from src.ui.renderer import Renderer


def enemy(**changes):
    values = dict(x=560, y=374, patrol_min=520, patrol_max=640)
    values.update(changes)
    return Enemy.from_definition(EnemyDefinition(**values))


@pytest.mark.parametrize('direction,expected', [(1, 569), (-1, 551)])
def test_speed_and_direction(direction, expected):
    e = enemy(direction=direction)
    e.step(.1)
    assert e.x == pytest.approx(expected)
    assert e.bounds.y == 374


@pytest.mark.parametrize('x,direction,dt,expected,facing', [
    (631, 1, .1, 640, -1), (529, -1, .1, 520, 1),
    (639, 1, 10, 640, -1), (521, -1, 10, 520, 1),
])
def test_clamp_and_reverse_on_exact_or_overshot_endpoints(x,direction,dt,expected,facing):
    e = enemy(x=x, direction=direction)
    e.step(dt)
    assert (e.x, e.direction) == (expected, facing)
    e.step(FIXED_DT)
    assert 520 < e.x < 640


def test_repeated_patrol_stays_in_bounds_and_reverses_both_ends():
    e = enemy()
    directions = set()
    endpoints = set()
    for _ in range(2400):
        e.step(FIXED_DT)
        assert 520 <= e.x <= 640
        directions.add(e.direction)
        if e.x in (520, 640):
            endpoints.add(e.x)
    assert directions == {-1, 1}
    assert endpoints == {520, 640}


def test_zero_time_does_not_move_or_turn():
    e = enemy(x=640)
    e.step(0)
    assert (e.x, e.direction) == (640, 1)


@pytest.mark.parametrize('dt', [-1, float('inf'), float('nan')])
def test_invalid_time_rejected(dt):
    with pytest.raises(ValueError):
        enemy().step(dt)


@pytest.mark.parametrize('changes', [dict(patrol_max=520), dict(x=700), dict(speed=0),
                                     dict(direction=0), dict(width=0), dict(y=float('nan'))])
def test_invalid_blueprint_rejected(changes):
    with pytest.raises(ValueError):
        enemy(**changes)


def test_fresh_levels_have_independent_patrol_state_and_preserve_blueprint():
    a, b = Level.from_definition(), Level.from_definition()
    a.enemies[0].step(.1)
    assert a.enemies[0] is not b.enemies[0]
    assert b.enemies[0].x == DEFAULT_LEVEL.enemies[0].x == 560
    assert Level.from_definition().enemies[0].direction == 1


def test_game_advances_enemy_without_changing_stationary_player_or_score():
    game = Game(Renderer())
    for _ in range(120):
        game.update(FIXED_DT)
    assert game.level.enemies[0].x != 560
    assert game.player.x == 460 and game.player.y == 350
    assert game.level.score == 0 and len(game.level.coins) == 4


def test_enemy_view_is_snapshot_not_live_state():
    e = enemy()
    view = e.snapshot()
    e.step(.1)
    assert view.bounds.x == 560
    assert e.snapshot().bounds.x == 569
