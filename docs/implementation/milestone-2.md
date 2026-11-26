# Milestone 2 — The timed game loop

Status: CONFIRMED by owner on 2026-11-26; Milestone 3 authorized.
Date: 2026-11-26. Owner confirmed Milestone 1 and authorized this milestone in chat.

## Objective and scope

Replace the blocking window-event wait with a timed loop that repeatedly polls input events, advances fixed updates, draws the current view and presents the display. Make activity observable without introducing a player, levels or controls from later milestones.

Requirements: FR-001 (initialization foundation, still partial); FR-015 (clean exit in the current window); NFR-001 (frame pacing and elapsed-time infrastructure); NFR-003/005/007 (maintainable, modular and testable timing). The complete game performance and gameplay acceptance criteria remain future verification.

## Steps performed

1. Reviewed the approved fixed-step contract and existing window lifecycle.
2. Added named timing constants: target 60 FPS, fixed step 1/120 second, elapsed cap 0.1 seconds and maximum 12 updates per frame.
3. Extracted FixedStepTimer into a module without Pygame imports for deterministic tests.
4. Added Game.update and Game.process_frame, with LoopStats as an immutable view for rendering.
5. Replaced the blocking event wait with per-frame event polling and quit priority; retained guaranteed cleanup.
6. Added frame/update counts, simulated time, recent FPS and an activity marker to the window.
7. Updated VS Code launch name, timing tests, lifecycle regressions, source documentation and handbook status.
8. Ran automated and native desktop checks; recorded results separately.

## Loop order

- Clock.tick paces rendering toward 60 FPS and returns elapsed milliseconds, converted to seconds.
- Poll the event queue. Window close or Escape ends the run before any further update or draw.
- Add up to 0.1 seconds to the accumulator. Execute equal 1/120-second updates, at most 12 per frame, retaining fractional time and discarding any excess whole-step backlog.
- Render one frame from the current diagnostics and present it with display.flip.
- Repeat until exit; release Pygame resources even if an error occurs.

A short stall is deliberately not replayed in full: this prevents a large burst of catch-up work. For normal schedules, 30, 60 and 144 render frames over one second all produce 120 updates. FPS is a recent sample, not a guaranteed exact rate.

## Modules and responsibilities

| File | Change and reason |
|---|---|
| src/game/config.py | Explicit timing constants and milestone window title |
| src/game/timing.py | Pure FixedStepTimer; owns the accumulator and step budget |
| src/game/loop_stats.py | Frozen diagnostics record; rendering reads but cannot mutate it |
| src/game/game.py | Window lifecycle, input/update/render ordering and update hook |
| src/ui/renderer.py | Displays timing diagnostics and a marker driven by simulated time |
| tests/test_window.py | Retains initialization, Escape/close and error-cleanup regression coverage |
| tests/test_timing.py | Render-rate independence, fractional carry, stall cap and invalid input checks |
| tests/test_game_loop.py | Integration check of pacing and exit-before-update/render ordering |
| .vscode/launch.json | Milestone 2 launch name, same module and environment |

The approved design placed timing coordination in Game. A small helper now owns its arithmetic so it can be tested without opening a display. LoopStats gives the renderer a read-only view. This refines the approved modular design without adding an engine, dependency, or new gameplay feature. Future GameSession.step will be called from the update hook when those rules exist. Current update calls only advance diagnostic simulation time.

No new dependencies were needed. Existing virtual environment and launch command are reused.

## Run and inspect in VS Code

From the repository root:

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
```

In VS Code choose **Platform Adventure — Milestone 2**, then F5. Place a breakpoint inside Game.process_frame or Game.update to inspect elapsed seconds, the accumulator and update count. Debugger stops cause long elapsed times; the catch-up cap handles them. Interactive breakpoint stepping is not automatically claimed as verified.

The visible marker is a loop diagnostic, not a player or platform. There are no movement keys, jumping, gravity, collisions, coins or enemies yet.

## Evidence and gate

See [Milestone 2 verification](../testing/milestone-2-results.md). Milestone 1 is confirmed. Wait for owner confirmation of Milestone 2 before beginning Milestone 3 (player and keyboard controls).

## Technical references

[Pygame Clock documentation](https://www.pygame.org/docs/ref/time.html) and [Pygame event queue documentation](https://www.pygame.org/docs/ref/event.html) informed the pacing and event-processing implementation.

## Verification outcome and gate

All 14 automated tests passed. The 60-second Cocoa run averaged 59.34 FPS on this diagnostic screen; native queued QUIT and Escape released resources correctly. Physical input and interactive breakpoint stepping remain manual review checks. See [full results](../testing/milestone-2-results.md) and the rendered-screen evidence. Stop for owner confirmation before Milestone 3.

## Subsequent owner confirmation

Milestone 2 was confirmed on 2026-11-26. Its original review gate above is historical. Current gate: confirm Milestone 3 before Milestone 4.
