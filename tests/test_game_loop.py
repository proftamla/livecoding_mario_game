"""Check event/update/render ordering and frame pacing as one integration."""

import pygame

from src.game.config import TARGET_FPS
from src.game.game import Game
from src.ui.renderer import Renderer


def test_frames_are_paced_and_quit_prevents_further_update_or_render(monkeypatch):
    operations = []

    class Clock:
        def tick(self, target):
            operations.append(("tick", target))
            return 25  # 0.025 seconds should yield exactly three fixed updates.

        def get_fps(self):
            return 40.0

    frames = iter([[], [pygame.event.Event(pygame.QUIT)]])
    monkeypatch.setattr(pygame.time, "Clock", Clock)

    def events():
        operations.append(("events",))
        return next(frames)

    monkeypatch.setattr(pygame.event, "get", events)
    renderer = Renderer()
    draw = renderer.draw

    def record_draw(screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        operations.append(("draw", stats.frame_count, stats.update_count))
        draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)

    monkeypatch.setattr(renderer, "draw", record_draw)
    game = Game(renderer)
    game.run()
    assert operations == [
        ("tick", TARGET_FPS), ("events",), ("draw", 1, 3),
        ("tick", TARGET_FPS), ("events",),
    ]
    assert game.stats.update_count == 3
    assert not game.running
    assert not pygame.display.get_init()


def test_keyboard_drives_player_and_release_stops_before_quit(monkeypatch):
    from src.game.config import PLAYER_SPAWN, PLAYER_SPEED

    class Clock:
        def tick(self, target):
            return 100

        def get_fps(self):
            return 10.0

    frames = iter([
        [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RIGHT)],
        [pygame.event.Event(pygame.KEYUP, key=pygame.K_RIGHT)],
        [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_LEFT), pygame.event.Event(pygame.QUIT)],
    ])
    monkeypatch.setattr(pygame.time, 'Clock', Clock)
    monkeypatch.setattr(pygame.event, 'get', lambda: next(frames))
    renderer = Renderer()
    draw = renderer.draw
    positions = []

    def observe(screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        positions.append((player.x, player.vx))
        draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)

    monkeypatch.setattr(renderer, 'draw', observe)
    game = Game(renderer)
    game.run()
    expected_x = PLAYER_SPAWN[0] + PLAYER_SPEED * 0.1
    assert len(positions) == 2
    assert positions[0] == (expected_x, PLAYER_SPEED)
    assert positions[1] == (expected_x, 0)
    assert game.player.x == expected_x


def test_space_held_through_landing_needs_fresh_press_to_jump_again(monkeypatch):
    from src.game.config import PLAYER_SPAWN

    class Clock:
        def tick(self, target):
            return 100

        def get_fps(self):
            return 10.0

    batches = iter(
        [[pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE)]]
        + [[] for _ in range(9)]
        + [[pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE, repeat=True)]]
        + [[pygame.event.Event(pygame.KEYUP, key=pygame.K_SPACE),
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE)]]
        + [[pygame.event.Event(pygame.QUIT)]]
    )
    monkeypatch.setattr(pygame.time, 'Clock', Clock)
    monkeypatch.setattr(pygame.event, 'get', lambda: next(batches))
    renderer = Renderer()
    draw = renderer.draw
    snapshots = []

    def observe(screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        snapshots.append(player)
        draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)

    monkeypatch.setattr(renderer, 'draw', observe)
    Game(renderer).run()
    assert snapshots[0].y < PLAYER_SPAWN[1]
    assert all(p.grounded and p.y == PLAYER_SPAWN[1] for p in snapshots[7:11])
    assert snapshots[-1].y < PLAYER_SPAWN[1] and not snapshots[-1].grounded
