"""FR-010 health, immunity and fall recovery with trigger-order regressions."""
import pytest
from src.entities.coin import Coin
from src.entities.enemy import Enemy, EnemyDefinition
from src.entities.player import Player
from src.game.config import FIXED_DT, FALL_Y, PLAYER_SPAWN
from src.game.game import Game
from src.levels.definition import LevelDefinition, GROUND_AND_WALLS
from src.levels.level import Level
from src.systems.damage import DamageSystem
from src.systems.geometry import AABB
from src.systems.input_frame import InputFrame
from src.ui.renderer import Renderer


def test_starts_with_three_health_and_no_immunity():
    p = Player()
    assert p.health == 3 and p.immunity_remaining == 0
    assert p.snapshot().health == 3


def test_contact_damage_once_then_immune_until_one_second():
    p = Player()
    assert p.take_damage() and p.health == 2
    for _ in range(119):
        p.tick_immunity(FIXED_DT)
        assert not p.take_damage()
    p.tick_immunity(FIXED_DT)
    assert p.immunity_remaining == 0
    assert p.take_damage() and p.health == 1


def test_health_never_negative_even_for_repeated_bypassed_damage():
    p = Player()
    for _ in range(20):
        p.take_damage(bypass_immunity=True)
    assert p.health == 0
    assert not p.take_damage(bypass_immunity=True)


@pytest.mark.parametrize('dt', [-1, float('inf'), float('nan')])
def test_invalid_immunity_time_rejected(dt):
    with pytest.raises(ValueError):
        Player().tick_immunity(dt)


def test_immunity_expiry_clamps_to_zero_and_view_is_snapshot():
    p = Player()
    p.take_damage()
    view = p.snapshot()
    p.tick_immunity(2)
    assert p.immunity_remaining == 0
    assert view.immunity_remaining == 1


def contact_level():
    level = Level.from_definition()
    d = EnemyDefinition(x=460, y=374, patrol_min=400, patrol_max=600)
    level.enemies = (Enemy.from_definition(d), Enemy.from_definition(d))
    return level


def test_simultaneous_enemies_remove_only_one_health():
    level = contact_level()
    damage = DamageSystem()
    assert damage.handle_enemy_contact(level)
    assert level.player.health == 2
    assert not damage.handle_enemy_contact(level)
    assert level.player.health == 2


def test_no_overlap_or_edge_tangency_causes_no_damage():
    level = contact_level()
    level.player.x = 420  # Right edge touches enemy left.
    assert not DamageSystem().handle_enemy_contact(level)
    assert level.player.health == 3


def test_fall_bypasses_immunity_resets_motion_and_preserves_progress():
    level = Level.from_definition()
    level.score = 10
    level.coins = level.coins[1:]
    before = level.coins
    level.player.take_damage()
    level.player.x, level.player.y = 50, FALL_Y
    level.player.vx, level.player.vy = -300, 900
    assert DamageSystem().handle_fall(level)
    p = level.player
    assert p.health == 1 and p.immunity_remaining == 1
    assert (p.x, p.y) == PLAYER_SPAWN
    assert p.vx == p.vy == 0 and p.grounded
    assert level.score == 10 and level.coins == before


def test_fall_trigger_only_when_player_top_reaches_window_bottom():
    level = Level.from_definition()
    level.player.y = FALL_Y - .1
    assert not DamageSystem().handle_fall(level)
    assert level.player.health == 3


def test_lethal_fall_does_not_respawn_or_reduce_below_zero():
    level = Level.from_definition()
    level.player.health = 1
    level.player.y = FALL_Y
    DamageSystem().handle_fall(level)
    assert level.player.health == 0 and level.player.y == FALL_Y
    DamageSystem().handle_fall(level)
    assert level.player.health == 0


def test_fresh_level_restores_health_and_has_no_immunity():
    a, b = Level.from_definition(), Level.from_definition()
    a.player.take_damage()
    assert b.player.health == 3 and b.player.immunity_remaining == 0


def test_game_collects_coin_before_enemy_damage():
    game = Game(Renderer())
    game.level = contact_level()
    game.level.coins = (Coin(AABB(470, 370, 20, 24)),)
    game.update(FIXED_DT)
    assert game.level.score == 10 and not game.level.coins
    assert game.player.health == 2


def test_fall_skips_coin_and_enemy_triggers_in_same_step():
    game = Game(Renderer())
    game.level = contact_level()
    game.level.coins = (Coin(AABB(470, 370, 20, 24)),)
    game.player.y = FALL_Y
    game.update(FIXED_DT)
    assert game.player.health == 2 and game.player.immunity_remaining == 1
    assert game.level.score == 0 and len(game.level.coins) == 1


def test_custom_airborne_spawn_is_restored_without_false_grounding():
    level = Level.from_definition(LevelDefinition((460, 100), GROUND_AND_WALLS))
    level.player.y = FALL_Y
    DamageSystem().handle_fall(level)
    assert level.player.y == 100 and not level.player.grounded


def test_default_left_pit_is_reachable_by_normal_movement_and_respawns():
    game = Game(Renderer())
    game.input = InputFrame(horizontal=-1)
    for _ in range(300):
        game.update(FIXED_DT)
        if game.player.health < 3:
            break
    assert game.player.health == 2
    assert (game.player.x, game.player.y) == PLAYER_SPAWN
    assert game.level.score == 10
    assert game.player.immunity_remaining == 1
