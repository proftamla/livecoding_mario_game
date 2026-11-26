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

    def record_draw(screen, stats):
        operations.append(("draw", stats.frame_count, stats.update_count))
        draw(screen, stats)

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
