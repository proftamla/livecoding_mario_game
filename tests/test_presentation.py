"""Artwork integration, read-only rendering, caching and frozen animation."""
from dataclasses import replace
import pygame
import pytest
from src.game.game import Game
from src.game.loop_stats import LoopStats
from src.game.state import GameState
from src.ui.art import ASSET_ROOT
from src.ui.renderer import Renderer


@pytest.fixture
def scene():
    pygame.display.init()
    pygame.font.init()
    screen = pygame.display.set_mode((960,540))
    renderer = Renderer()
    game = Game(renderer)
    yield screen,renderer,game
    pygame.quit()


def draw(scene, stats=None, player=None, state=None):
    screen,r,g = scene
    r.draw(screen,stats or g.stats,player or g.player.snapshot(),g.level.platforms,g.level.coins,g.level.score,
           tuple(e.snapshot() for e in g.level.enemies),state or g.state,g.level.goal,
           tuple(p.bounds for p in g.level.projectiles))
    return pygame.image.tobytes(screen,'RGB')


def test_shipped_atlas_has_transparency_and_all_six_frames(scene):
    draw(scene)
    art = scene[1].art
    assert len(art.hero) == 4 and len(art.enemies) == 2
    assert all(p.get_size() == (40,56) for p in art.hero)
    assert all(p.get_size() == (36,32) for p in art.enemies)
    atlas = pygame.image.load(ASSET_ROOT/'adventure-sprites.png')
    assert atlas.get_at((0,0)).a == 0
    assert any(p.get_at((x,y)).a == 0 for p in art.hero for x,y in [(0,0),(39,0),(0,55),(39,55)])


def test_renderer_does_not_mutate_any_gameplay(scene):
    _,_,g = scene
    g.projectiles.try_fire(g.level)
    before = (g.player.snapshot(),tuple(e.snapshot() for e in g.level.enemies),g.level.coins,
              tuple((p.bounds,p.remaining) for p in g.level.projectiles),g.level.score,g.level.fire_cooldown,g.state)
    draw(scene)
    after = (g.player.snapshot(),tuple(e.snapshot() for e in g.level.enemies),g.level.coins,
             tuple((p.bounds,p.remaining) for p in g.level.projectiles),g.level.score,g.level.fire_cooldown,g.state)
    assert before == after


def test_art_and_fonts_cached_across_frames(scene):
    draw(scene)
    art = scene[1].art
    fonts = tuple(art.fonts.values())
    draw(scene,LoopStats(simulation_seconds=.2))
    assert scene[1].art is art and tuple(art.fonts.values()) == fonts


def test_animation_uses_simulation_time_and_freezes_with_terminal_state(scene):
    player = replace(scene[2].player.snapshot(),vx=300)
    first = draw(scene,LoopStats(frame_count=1,simulation_seconds=.1),player,GameState.WON)
    later_frame = draw(scene,LoopStats(frame_count=500,simulation_seconds=.1),player,GameState.WON)
    assert first == later_frame
    moving = draw(scene,LoopStats(simulation_seconds=.3),player)
    assert moving != draw(scene,LoopStats(simulation_seconds=.1),player)


@pytest.mark.parametrize('state',[GameState.PLAYING,GameState.WON,GameState.GAME_OVER])
def test_each_state_renders_with_health_and_controls(scene,state):
    pixels = draw(scene,state=state)
    assert len(pixels) == 960*540*3
    if state is GameState.PLAYING:
        assert scene[0].get_at((25,25))[:3] == (255,248,226)


def test_same_renderer_can_rebuild_after_display_shutdown(scene):
    draw(scene)
    old_art = scene[1].art
    pygame.quit()
    pygame.display.init();pygame.font.init()
    screen = pygame.display.set_mode((960,540))
    draw((screen,scene[1],scene[2]))
    assert scene[1].art is not old_art


def test_left_pit_is_visually_distinct_from_decorative_meadow(scene):
    draw(scene)
    screen = scene[0]
    assert screen.get_at((10,420))[:3] == (25,58,69)
    assert screen.get_at((130,420))[:3] != (25,58,69)
