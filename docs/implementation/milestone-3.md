# Milestone 3 — Player and keyboard controls

Status: CONFIRMED by owner on 2026-11-26; Milestone 4 authorized.
Date: 2026-11-26. Owner confirmed Milestone 2 and authorized player/keyboard controls in chat.

## Objective and requirements

Add a simple visible player that moves left/right while a supported key is held, stops on release, and remains inside the window. Primary requirement: FR-002. FR-001 now creates a player but still lacks later level/score/health features. FR-014 has controls and diagnostics only. FR-015 remains covered by regression tests. NFR-001/003/005/007 guide timing, separation and verification.

Jumping/gravity (FR-003/004), platform interaction/collision engine (FR-005/009), coins, enemies and other later milestones are not implemented. The horizontal window clamp is not a platform collision system.

## Steps performed

1. Reviewed scope and confirmed Milestone 2 approval.
2. Added a plain Python Player model and immutable PlayerView for rendering.
3. Added InputFrame and a Pygame InputManager adapter.
4. Connected input to each fixed update and drew the placeholder player.
5. Tested movement, key release, aliases, opposite keys, focus, timing and boundaries alongside previous regressions.
6. Ran the native Cocoa check with scripted SDL events and captured the display surface.
7. Updated VS Code launch configuration, UML, requirements progress and handbook; stopped at this gate.

## Controls and behavior

- Left or A: move left. Right or D: move right.
- Both logical directions held: cancel, even across aliases.
- Holding two keys for the same direction does not double speed; releasing one retains movement while its alias remains held.
- Release all movement keys: stop on the next simulation step; no coasting.
- Speed: 300 pixels/second; player: 40×56 pixels; spawn: X=460, Y=350 in the 960×540 window.
- X is clamped to [0, 920], keeping the whole body visible. Outward velocity becomes zero at a boundary; the opposite direction moves away immediately.
- Y remains 350. Space/Up do not jump in this milestone.
- Escape/window close exits, including after focus loss.
- On focus loss, clear held keys. On focus gain, require a new press; do not resume stale input.

## Design and affected files

| File | Responsibility |
|---|---|
| src/entities/player.py | Float position, speed, velocity, horizontal update and read-only PlayerView snapshot; no Pygame imports |
| src/systems/input_frame.py | Immutable horizontal direction and quit request; no Pygame imports |
| src/systems/input_manager.py | Poll events once per rendered frame; track KEYDOWN/KEYUP and focus; produce InputFrame |
| src/main.py | Compose Renderer and InputManager explicitly for Game |
| src/game/game.py | Use the same input for all fixed updates in a frame; own current Player until Level is introduced |
| src/game/config.py | Named player dimensions, spawn and speed |
| src/ui/renderer.py | Draw a mint placeholder rectangle and current position/velocity; read snapshots without changing the model |
| .vscode/launch.json | Milestone 3 launch name; unchanged environment/module |
| tests/test_player.py | Distance, release, edges, frame-rate independence and stall protection |
| tests/test_input.py | Actual SDL queue translation with a dummy display |
| tests/test_game_loop.py | Input-to-update-to-render integration and quit priority |
| tests/test_window.py | Retained lifecycle regressions with new Renderer signature |
| tools/check_milestone3_native.py | Reproducible scripted native input/rendering smoke check |

The composition root injects InputManager and Renderer into Game; the optional default InputManager keeps existing test/diagnostic launch helpers compatible.

Input is event-based: KEYDOWN/KEYUP maintain the held-key set instead of repeatedly moving on key-repeat messages. Multiple fixed updates reuse one frame input. The Player stays independent of rendering and SDL; the Renderer receives an immutable snapshot. Game owns the player directly during this incremental slice; Level ownership in the target architecture comes later.

## Run, inspect and test

From the repository root:

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
.venv/bin/python -m tools.check_milestone3_native
```

The native check expects macOS Cocoa and should retain focus while running. It posts SDL events and exits automatically; this is separate from physical-key testing.

In VS Code choose **Platform Adventure — Milestone 3** and press F5. Breakpoints in InputManager.poll or Player.move_horizontal let you inspect translated direction, X and velocity. The game window must have keyboard focus for normal play. Click it before using A/D or arrow keys.

See [verification results](../testing/milestone-3-results.md). No new dependencies were installed. Wait for owner confirmation before Milestone 4 (jumping and gravity).

## Technical reference

[Pygame keyboard documentation](https://www.pygame.org/docs/ref/key.html) describes KEYDOWN/KEYUP; [event documentation](https://www.pygame.org/docs/ref/event.html) describes the event queue and focus events.

## Verification outcome

35 automated tests passed; all 10 scripted native Cocoa stages passed. Physical-key review and debugger stepping remain explicit manual checks. See the results document above.

## Subsequent confirmation

Owner confirmed Milestone 3 and authorized Milestone 4 on 2026-11-26. Earlier implementation/status statements record that historical slice; current gate is Milestone 4 review before Milestone 5.
