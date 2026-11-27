"""Exercise the real Pygame lifecycle without a physical window."""

import pygame
import pytest

from src.game.config import WINDOW_SIZE, WINDOW_TITLE
from src.game.game import Game
from src.ui.renderer import Renderer


@pytest.mark.parametrize("exit_event", [pygame.QUIT, pygame.KEYDOWN])
def test_window_initializes_and_exits_cleanly(exit_event, monkeypatch):
    renderer = Renderer()
    draw = renderer.draw
    observations = []
    received = []
    get = pygame.event.get

    def record_events():
        events = get()
        received.extend((event.type, getattr(event, "key", None)) for event in events)
        return events

    monkeypatch.setattr(pygame.event, "get", record_events)

    def draw_and_request_exit(screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        draw(screen, stats, player, platforms, coins, score, enemies, state, goal, projectiles)
        observations.append((screen.get_size(), pygame.display.get_caption()[0]))
        # An unrelated key must not prevent the subsequent exit event.
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_a))
        pygame.event.post(pygame.event.Event(exit_event, key=pygame.K_ESCAPE))

    monkeypatch.setattr(renderer, "draw", draw_and_request_exit)
    Game(renderer).run()

    assert observations[0] == (WINDOW_SIZE, WINDOW_TITLE)
    assert (pygame.KEYDOWN, pygame.K_a) in received
    assert received[-1] == (exit_event, pygame.K_ESCAPE)
    assert not pygame.display.get_init()
    assert not pygame.font.get_init()


def test_resources_are_released_if_rendering_fails(monkeypatch):
    renderer = Renderer()

    def fail(screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        raise RuntimeError("Simulated drawing failure")

    monkeypatch.setattr(renderer, "draw", fail)
    with pytest.raises(RuntimeError, match="Simulated drawing failure"):
        Game(renderer).run()
    assert not pygame.display.get_init()
    assert not pygame.font.get_init()


def test_importing_entry_point_does_not_open_window():
    import src.main

    assert callable(src.main.main)
    assert not pygame.display.get_init()
