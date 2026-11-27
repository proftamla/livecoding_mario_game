"""Translate Pygame keyboard events into plain input, once per frame."""

import pygame

from src.systems.input_frame import InputFrame

LEFT_KEYS = {pygame.K_LEFT, pygame.K_a}
RIGHT_KEYS = {pygame.K_RIGHT, pygame.K_d}
MOVEMENT_KEYS = LEFT_KEYS | RIGHT_KEYS
CONTROL_KEYS = MOVEMENT_KEYS | {pygame.K_SPACE, pygame.K_r, pygame.K_f}


class InputManager:
    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self.held_keys: set[int] = set()
        self.focused = True

    def poll(self) -> InputFrame:
        quit_requested = False
        jump_pressed = False
        restart_pressed = False
        fire_pressed = False
        focus_lost = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_requested = True
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                quit_requested = True
            elif event.type == pygame.WINDOWFOCUSLOST:
                self.held_keys.clear()
                self.focused = False
                jump_pressed = False
                restart_pressed = False
                fire_pressed = False
                focus_lost = True
            elif event.type == pygame.WINDOWFOCUSGAINED:
                # Require a fresh press instead of resuming an old held direction.
                self.held_keys.clear()
                self.focused = True
            elif event.type == pygame.KEYDOWN and self.focused:
                # After reset/focus loss, OS repeats cannot revive a held control.
                if getattr(event, "repeat", False) and event.key not in self.held_keys:
                    continue
                if event.key == pygame.K_SPACE and event.key not in self.held_keys:
                    if not getattr(event, "repeat", False):
                        jump_pressed = True
                if event.key == pygame.K_r and event.key not in self.held_keys:
                    if not getattr(event, "repeat", False):
                        restart_pressed = True
                if event.key == pygame.K_f and event.key not in self.held_keys:
                    if not getattr(event, "repeat", False):
                        fire_pressed = True
                if event.key in CONTROL_KEYS:
                    self.held_keys.add(event.key)
            elif event.type == pygame.KEYUP:
                self.held_keys.discard(event.key)
        left = bool(self.held_keys & LEFT_KEYS)
        right = bool(self.held_keys & RIGHT_KEYS)
        return InputFrame(
            horizontal=int(right) - int(left), quit_requested=quit_requested,
            jump_pressed=jump_pressed, focus_lost=focus_lost, restart_pressed=restart_pressed, fire_pressed=fire_pressed,
        )
