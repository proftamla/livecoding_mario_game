"""Keyboard translation using the real SDL event queue on the dummy display."""

import pygame
import pytest

from src.systems.input_manager import InputManager


@pytest.fixture
def manager():
    pygame.display.init()
    pygame.display.set_mode((1, 1))
    pygame.event.clear()
    yield InputManager()
    pygame.quit()


def post(event_type, **attributes):
    pygame.event.post(pygame.event.Event(event_type, **attributes))


@pytest.mark.parametrize('key,direction', [
    (pygame.K_LEFT, -1), (pygame.K_a, -1),
    (pygame.K_RIGHT, 1), (pygame.K_d, 1),
])
def test_each_movement_key_holds_until_released(manager, key, direction):
    post(pygame.KEYDOWN, key=key)
    assert manager.poll().horizontal == direction
    assert manager.poll().horizontal == direction
    post(pygame.KEYUP, key=key)
    assert manager.poll().horizontal == 0


def test_opposite_keys_cancel_and_releasing_one_keeps_other_direction(manager):
    post(pygame.KEYDOWN, key=pygame.K_LEFT)
    post(pygame.KEYDOWN, key=pygame.K_d)
    assert manager.poll().horizontal == 0
    post(pygame.KEYUP, key=pygame.K_d)
    assert manager.poll().horizontal == -1


def test_aliases_do_not_double_speed_or_release_each_other(manager):
    post(pygame.KEYDOWN, key=pygame.K_LEFT)
    post(pygame.KEYDOWN, key=pygame.K_a)
    assert manager.poll().horizontal == -1
    post(pygame.KEYUP, key=pygame.K_LEFT)
    assert manager.poll().horizontal == -1
    post(pygame.KEYUP, key=pygame.K_a)
    assert manager.poll().horizontal == 0


def test_key_repeat_is_idempotent(manager):
    post(pygame.KEYDOWN, key=pygame.K_RIGHT)
    for _ in range(3):
        post(pygame.KEYDOWN, key=pygame.K_RIGHT, repeat=True)
    assert manager.poll().horizontal == 1
    post(pygame.KEYUP, key=pygame.K_RIGHT)
    assert manager.poll().horizontal == 0


def test_focus_loss_clears_held_keys_until_fresh_focused_press(manager):
    post(pygame.KEYDOWN, key=pygame.K_d)
    assert manager.poll().horizontal == 1
    post(pygame.WINDOWFOCUSLOST)
    assert manager.poll().horizontal == 0
    post(pygame.KEYDOWN, key=pygame.K_a)
    assert manager.poll().horizontal == 0
    post(pygame.WINDOWFOCUSGAINED)
    assert manager.poll().horizontal == 0
    post(pygame.KEYDOWN, key=pygame.K_a)
    assert manager.poll().horizontal == -1


def test_space_and_up_do_not_create_horizontal_motion(manager):
    post(pygame.KEYDOWN, key=pygame.K_SPACE)
    post(pygame.KEYDOWN, key=pygame.K_UP)
    assert manager.poll().horizontal == 0


@pytest.mark.parametrize('exit_type', [pygame.QUIT, pygame.KEYDOWN])
def test_quit_remains_available_even_when_unfocused(manager, exit_type):
    post(pygame.WINDOWFOCUSLOST)
    post(exit_type, key=pygame.K_ESCAPE)
    assert manager.poll().quit_requested


def test_space_is_a_press_edge_not_a_held_or_repeat_request(manager):
    post(pygame.KEYDOWN, key=pygame.K_SPACE)
    assert manager.poll().jump_pressed
    assert not manager.poll().jump_pressed
    post(pygame.KEYDOWN, key=pygame.K_SPACE, repeat=True)
    assert not manager.poll().jump_pressed
    post(pygame.KEYUP, key=pygame.K_SPACE)
    post(pygame.KEYDOWN, key=pygame.K_SPACE)
    assert manager.poll().jump_pressed


def test_repeat_without_initial_press_does_not_create_jump(manager):
    post(pygame.KEYDOWN, key=pygame.K_SPACE, repeat=True)
    assert not manager.poll().jump_pressed


def test_focus_loss_in_same_event_batch_cancels_jump(manager):
    post(pygame.KEYDOWN, key=pygame.K_SPACE)
    post(pygame.WINDOWFOCUSLOST)
    frame = manager.poll()
    assert frame.focus_lost and not frame.jump_pressed
