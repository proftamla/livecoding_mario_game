# Milestone 4 — Jumping and gravity

Status: CONFIRMED by owner on 2026-11-26; Milestone 5 authorized.
Date: 2026-11-26. Owner confirmed Milestone 3 and authorized jumping/gravity in chat.

## Objective and requirements

Implement FR-003 (grounded Space jump) and FR-004 (gravity and supported rest). Retain FR-002 horizontal controls and FR-015 exit behavior. NFR-001/003/005/007 guide fixed-step motion, module separation and tests. Full-game acceptance remains incomplete.

The temporary flat floor at Y=406 makes jump/landing behavior reviewable. It is a single scalar constraint, not an implementation of raised platforms, side/underside collision, Level or CollisionManager. Those are Milestone 5. No coins, enemies or later features are added.

## Steps performed

1. Confirmed Milestone 3 approval and reviewed input/timing contracts.
2. Added vertical velocity, grounded state and grounded-only jump impulse to Player.
3. Added a Pygame-independent PhysicsSystem for gravity, downward-speed cap and floor landing.
4. Added single-press Space input and a Game buffer consumed on the next fixed update.
5. Added tests for the jump arc, landing, held/airborne presses, focus loss, fractional frames and render-rate independence.
6. Ran native Cocoa scripted input checks; investigated one non-reproduced failure with focus diagnostics, then retained both observations.
7. Updated renderer, VS Code launch name, UML, README and handbook, then stopped for review.

## Behavior and constants

- Left/Right and A/D still move horizontally at 300 px/s.
- Space KEYDOWN initiates a jump only while grounded. Releasing/pressing again is needed for another jump; holding/repeat events do not retrigger after landing.
- A fresh airborne press is consumed without changing vertical velocity; it does not become a delayed jump on landing.
- Positive Y points down. Jump impulse is -600 px/s; gravity is +1800 px/s²; downward speed caps at 900 px/s.
- The 120 Hz update applies jump, horizontal movement, gravity, vertical movement and downward floor contact in that order. Gravity is applied before vertical displacement (semi-implicit Euler).
- The player starts at Y=350, height=56, with its feet on the temporary floor. Typical jump height is approximately 97.5 px in this discrete simulation; no variable-height jump or double-jump is included.
- On landing: feet align exactly with the floor, vertical speed becomes zero, grounded becomes true. Resting updates do not accumulate visible jitter.
- A jump edge arriving in a frame with no fixed update remains pending until the first update. It is consumed once across all catch-up updates. Focus loss clears pending/held input; gravity continues.
- Escape/window close still exits before subsequent update/render work.

## Affected modules and design

| File | Responsibility |
|---|---|
| src/entities/player.py | Add vy/grounded and request_jump; snapshots expose read-only vertical state |
| src/systems/physics.py | Pure gravity, vertical integration and temporary floor contact |
| src/systems/input_frame.py | jump_pressed edge plus focus_lost flag |
| src/systems/input_manager.py | Recognize fresh non-repeat Space presses and clear them on focus loss |
| src/game/game.py | Buffer/consume the jump edge and invoke PhysicsSystem per fixed update |
| src/game/config.py | Central gravity, jump speed, fall-speed cap and provisional floor height |
| src/ui/renderer.py | Draw floor, player Y/vertical speed and grounded/airborne status |
| tests/test_jumping.py | Physical outcomes and buffering/catch-up/timing edge cases |
| tests/test_input.py | Space press/repeat/release/focus translation |
| tests/test_game_loop.py | End-to-end SDL hold/land/fresh-press behavior |
| tools/check_milestone4_native.py | Reproducible native-window jump smoke check with focus diagnostics |
| .vscode/launch.json | Milestone 4 name; same environment and module |

This implements the approved vertical-motion slice. The flat-floor branch is intentionally temporary and will be replaced by solid geometry in Milestone 5. Player and PhysicsSystem contain no Pygame imports; InputManager and Renderer remain adapters. No new dependencies are needed.

## Run, test and inspect

From the repository root:

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
.venv/bin/python -m tools.check_milestone4_native
```

In VS Code select **Platform Adventure — Milestone 4**, then F5. Click the game window to focus it; move with A/D or arrows and jump with Space. Breakpoints in Player.request_jump, PhysicsSystem.step_player or Game.update expose impulse, acceleration and landing. Interactive debugger stepping and physical key presses remain manual review items.

The native check expects macOS Cocoa, posts scripted SDL events and exits automatically. Keep its window focused. See [test results](../testing/milestone-4-results.md) for evidence and the first-attempt diagnostic record.

## Gate

50 automated tests passed. The native diagnostic rerun passed all 7 stages. Wait for owner confirmation before Milestone 5: platforms and collision detection.

## Subsequent confirmation

Owner requested proceeding to the next milestone after review, confirming Milestone 4 and authorizing Milestone 5. The earlier scalar-floor notes describe the historical Milestone 4 slice.
