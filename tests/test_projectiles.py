"""FR-016 optional extension: shooting, swept hits, buffering and reset."""
import pygame
import pytest
from src.entities.enemy import Enemy, EnemyDefinition
from src.entities.platform import Platform
from src.entities.projectile import Projectile
from src.game.config import FIXED_DT, FALL_Y, FIRE_COOLDOWN
from src.game.game import Game
from src.game.state import GameState
from src.levels.level import Level
from src.systems.geometry import AABB
from src.systems.input_frame import InputFrame
from src.systems.input_manager import InputManager
from src.systems.projectiles import ProjectileSystem
from src.ui.renderer import Renderer


def target(x):
    return Enemy.from_definition(EnemyDefinition(x=x, y=374, patrol_min=x-10, patrol_max=x+10))


def test_fire_edge_survives_frames_without_fixed_update():
    game = Game(Renderer())
    game.process_frame(0, input_frame=InputFrame(fire_pressed=True))
    game.process_frame(0, input_frame=InputFrame())
    game.process_frame(FIXED_DT, input_frame=InputFrame())
    assert len(game.level.projectiles) == 1
    assert not game.pending_fire


@pytest.mark.parametrize('direction,x,vx', [(1,500,600), (-1,448,-600)])
def test_fire_spawns_ahead_in_last_direction(direction,x,vx):
    level = Level.from_definition()
    level.player.set_horizontal(direction)
    level.player.set_horizontal(0)
    system = ProjectileSystem()
    assert system.try_fire(level)
    shot = level.projectiles[0]
    assert (shot.x, shot.y, shot.vx) == (x,374,vx)
    assert level.player.snapshot().facing == direction


def test_cooldown_consumes_rapid_attempt_then_allows_after_exact_interval():
    level = Level.from_definition()
    system = ProjectileSystem()
    assert system.try_fire(level)
    for _ in range(29):
        system.tick_cooldown(level, FIXED_DT)
        assert not system.try_fire(level)
    system.tick_cooldown(level, FIXED_DT)
    assert system.try_fire(level) and len(level.projectiles) == 2


def test_fire_moves_without_gravity_and_snapshot_stays_immutable():
    level = Level.from_definition()
    level.enemies = ()
    system = ProjectileSystem()
    system.try_fire(level)
    shot = level.projectiles[0]
    view = shot.bounds
    system.step(level, .05)
    assert shot.x == 530 and shot.y == 374
    assert view.x == 500


@pytest.mark.parametrize('direction', [-1, 1])
def test_high_speed_sweep_hits_thin_solid_in_either_direction(direction):
    level = Level.from_definition()
    level.enemies = ()
    level.platforms = (Platform(AABB(300,370,1,20)),)
    level.projectiles = (Projectile(100 if direction > 0 else 500,374,direction*6000),)
    ProjectileSystem().step(level,.1)
    assert not level.projectiles


def test_nearest_enemy_hit_removes_only_one_and_does_not_award_score():
    level = Level.from_definition()
    near, far = target(560), target(620)
    level.enemies = (far,near)  # Deliberately reverse spatial order.
    level.projectiles = (Projectile(500,374,6000),)
    ProjectileSystem().step(level,.1)
    assert level.enemies == (far,) and not level.projectiles
    assert level.score == 0 and len(level.coins) == 4


@pytest.mark.parametrize('wall_x,enemy_x,killed', [(540,560,False),(600,540,True),(560,560,False)])
def test_first_hit_and_solid_priority_for_exact_ties(wall_x,enemy_x,killed):
    level = Level.from_definition()
    enemy = target(enemy_x)
    level.enemies = (enemy,)
    level.platforms = (Platform(AABB(wall_x,370,1,30)),)
    level.projectiles = (Projectile(500,374,6000),)
    ProjectileSystem().step(level,.1)
    assert (not level.enemies) == killed
    assert not level.projectiles


def test_multiple_shots_can_remove_separate_enemies_without_duplicate_hits():
    level = Level.from_definition()
    level.enemies = (target(560), target(620))
    level.projectiles = (Projectile(500,374,6000), Projectile(500,374,6000))
    ProjectileSystem().step(level,.1)
    assert not level.enemies and not level.projectiles


def test_initial_overlap_consumes_shot_but_vertical_tangency_does_not_hit():
    level = Level.from_definition()
    level.enemies = (target(560),)
    level.projectiles = (Projectile(560,374,600),)
    ProjectileSystem().step(level,FIXED_DT)
    assert not level.enemies
    level.enemies = (target(560),)
    level.projectiles = (Projectile(500,366,600),) # Bottom touches enemy top.
    ProjectileSystem().step(level,.1)
    assert len(level.enemies) == 1 and len(level.projectiles) == 1


def test_expired_and_outside_shots_are_removed_without_hits_beyond_lifetime():
    level = Level.from_definition()
    level.platforms = ()
    level.enemies = (target(560),)
    level.projectiles = (Projectile(500,374,600,remaining=.01), Projectile(959,100,600))
    ProjectileSystem().step(level,.1)
    assert not level.projectiles and len(level.enemies) == 1


@pytest.mark.parametrize('dt', [-1,float('inf'),float('nan')])
def test_invalid_projectile_time_is_rejected(dt):
    system = ProjectileSystem()
    with pytest.raises(ValueError):
        system.step(Level.from_definition(),dt)
    with pytest.raises(ValueError):
        system.tick_cooldown(Level.from_definition(),dt)


def test_focus_loss_clears_buffered_fire_and_fall_clears_shots():
    game = Game(Renderer())
    game.process_frame(0,input_frame=InputFrame(fire_pressed=True))
    game.process_frame(FIXED_DT,input_frame=InputFrame(focus_lost=True))
    assert not game.pending_fire and not game.level.projectiles
    game.projectiles.try_fire(game.level)
    game.player.y = FALL_Y
    game.pending_fire = True
    game.update(FIXED_DT)
    assert not game.level.projectiles and not game.pending_fire
    assert game.player.health == 2


@pytest.mark.parametrize('state',[GameState.WON,GameState.GAME_OVER])
def test_terminal_freezes_shots_cooldown_and_restart_clears_all(state):
    game = Game(Renderer())
    game.projectiles.try_fire(game.level)
    before = game.level.projectiles[0].bounds
    cooldown = game.level.fire_cooldown
    game.state = state
    game.process_frame(.1,input_frame=InputFrame(fire_pressed=True))
    assert game.level.projectiles[0].bounds == before
    assert game.level.fire_cooldown == cooldown and not game.pending_fire
    game.level.enemies = ()
    game.player.facing = -1
    assert game.restart()
    assert not game.level.projectiles and game.level.fire_cooldown == 0
    assert len(game.level.enemies) == 1 and game.player.facing == 1


def test_shot_kills_before_same_step_contact_damage():
    game = Game(Renderer())
    game.level.enemies = (target(490),)
    game.pending_fire = True
    game.update(FIXED_DT)
    assert not game.level.enemies and game.player.health == 3


def test_ground_shot_can_defeat_default_enemy_and_player_can_still_win():
    game = Game(Renderer())
    game.process_frame(FIXED_DT,input_frame=InputFrame(fire_pressed=True))
    for _ in range(60):
        game.update(FIXED_DT)
    assert not game.level.enemies and game.level.score == 0
    game.input = InputFrame(horizontal=1)
    for _ in range(200):
        game.update(FIXED_DT)
    assert game.state is GameState.WON and game.player.health == 3


def test_f_key_is_press_edge_cleared_by_focus_loss_and_reset():
    pygame.display.init()
    pygame.display.set_mode((1,1))
    pygame.event.clear()
    manager = InputManager()
    def post(kind,**attrs):
        pygame.event.post(pygame.event.Event(kind,**attrs))
    try:
        post(pygame.KEYDOWN,key=pygame.K_f)
        assert manager.poll().fire_pressed
        assert not manager.poll().fire_pressed
        post(pygame.KEYDOWN,key=pygame.K_f,repeat=True)
        assert not manager.poll().fire_pressed
        post(pygame.KEYUP,key=pygame.K_f)
        post(pygame.KEYDOWN,key=pygame.K_f)
        post(pygame.WINDOWFOCUSLOST)
        assert not manager.poll().fire_pressed
        post(pygame.KEYDOWN,key=pygame.K_f)
        assert not manager.poll().fire_pressed
        manager.reset()
        post(pygame.KEYDOWN,key=pygame.K_f,repeat=True)
        assert not manager.poll().fire_pressed
    finally:
        pygame.quit()


def test_one_press_is_consumed_during_cooldown_and_does_not_auto_fire():
    game = Game(Renderer())
    game.level.enemies = ()
    game.process_frame(FIXED_DT,input_frame=InputFrame(fire_pressed=True))
    first = game.level.projectiles[0]
    game.process_frame(.1,input_frame=InputFrame(fire_pressed=True))
    game.process_frame(.1,input_frame=InputFrame())
    game.process_frame(.1,input_frame=InputFrame())
    assert game.level.projectiles == (first,)
    assert game.level.fire_cooldown == 0


def test_simultaneous_jump_and_fire_preserves_both_edges():
    game = Game(Renderer())
    game.process_frame(FIXED_DT,input_frame=InputFrame(jump_pressed=True,fire_pressed=True))
    assert game.player.vy < 0 and len(game.level.projectiles) == 1


def test_zero_time_leaves_projectiles_unchanged_and_dead_player_cannot_fire():
    level = Level.from_definition()
    system = ProjectileSystem()
    system.try_fire(level)
    shot = level.projectiles[0]
    before = (shot.bounds,shot.remaining)
    system.step(level,0)
    assert (shot.bounds,shot.remaining) == before
    level.player.health = 0
    level.fire_cooldown = 0
    assert not system.try_fire(level)
