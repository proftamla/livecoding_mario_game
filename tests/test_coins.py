"""Coin triggers, score ownership and movement integration (FR-006/007)."""

import pytest
from src.entities.coin import Coin
from src.game.config import FIXED_DT
from src.game.game import Game
from src.levels.definition import LevelDefinition, GROUND_AND_WALLS
from src.levels.level import Level
from src.systems.geometry import AABB
from src.systems.input_frame import InputFrame
from src.ui.renderer import Renderer


def scene(*coins):
    return Level.from_definition(LevelDefinition((460, 350), GROUND_AND_WALLS, tuple(coins)))


def test_collect_once_and_score_ten_even_after_many_updates():
    level = scene(Coin(AABB(470, 370, 20, 24)))
    assert level.collect_coins() == 1
    for _ in range(120):
        assert level.collect_coins() == 0
    assert level.score == 10
    assert level.coins == ()


def test_multiple_overlaps_award_each_and_keep_distant_coin():
    distant = Coin(AABB(700, 370, 20, 24))
    level = scene(Coin(AABB(465, 370, 20, 24)), Coin(AABB(480, 370, 20, 24)), distant)
    assert level.collect_coins() == 2
    assert level.score == 20
    assert level.coins == (distant,)


@pytest.mark.parametrize('bounds', [AABB(500, 370, 20, 24), AABB(450, 326, 20, 24), AABB(700, 370, 20, 24)])
def test_edge_contact_or_distance_does_not_collect(bounds):
    level = scene(Coin(bounds))
    assert level.collect_coins() == 0
    assert level.score == 0


def test_fresh_level_restores_coins_and_zero_score_without_mutating_blueprint():
    definition = LevelDefinition((460, 350), GROUND_AND_WALLS, (Coin(AABB(470, 370, 20, 24)),))
    first = Level.from_definition(definition)
    second = Level.from_definition(definition)
    first.collect_coins()
    assert first.score == 10
    assert second.score == 0 and second.coins == definition.coins
    assert Level.from_definition(definition).score == 0
    assert len(definition.coins) == 1


def test_game_update_collects_ground_coin_after_motion_without_blocking():
    game = Game(Renderer())
    game.input = InputFrame(horizontal=1)
    for _ in range(60):
        game.update(FIXED_DT)
    assert game.player.x == 610
    assert game.level.score == 10
    assert len(game.level.coins) == 3
    for _ in range(60):
        game.update(FIXED_DT)
    assert game.level.score == 10


def test_default_platform_coin_is_reachable_by_normal_jump():
    game = Game(Renderer())
    game.input = InputFrame(horizontal=1)
    for _ in range(64):
        game.update(FIXED_DT)
    game.pending_jump = True
    for _ in range(60):
        game.update(FIXED_DT)
    assert game.level.score == 20  # Ground coin plus right platform coin.
    assert game.player.grounded and game.player.y == 270
