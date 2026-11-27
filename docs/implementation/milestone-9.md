# Milestone 9 — Game over and restart

Date: 2026-11-27. Milestone 8 confirmed by the owner. Milestone 9 implemented and locally tested; await confirmation before Milestone 10 (goal and winning state).

## Objective and requirements

FR-011 / US-007: zero health immediately enters GAME_OVER, displays a message and stops active gameplay. FR-012: R from game over restores a fresh run. This also completes the game-over restart portion of FR-007 score reset and FR-014 terminal interface. Restart from victory remains pending the Milestone 10 victory state.

## Steps and affected modules

1. `src/game/state.py`: explicit PLAYING and GAME_OVER enum values. WON remains unimplemented until Milestone 10.
2. `src/game/game.py`: after damage, set GAME_OVER when health reaches zero. Guard every simulation update by state. Keep event polling, rendering, frame pacing and quit available. Clear pending jumps and accumulated time at terminal frames.
3. `src/systems/input_frame.py` and `input_manager.py`: fresh non-repeat R press edge, cleared by focus loss and ignored while unfocused.
4. `Game.restart()` accepts only GAME_OVER. `_start_run()` replaces Level and resets timing, diagnostics, input state and held keys. The restart frame returns without applying its old elapsed time or movement/jump requests.
5. `src/ui/renderer.py`: GAME OVER overlay with final score, R restart and Escape exit instructions. The renderer reads GameState; it never transitions it.
6. Update native diagnostic renderer signatures for the added state argument; add regression/system tests, docs and screenshots. Reopen a fresh game for review.

## Behavior and design

A lethal fixed step may finish coin collection and damage in the approved order, then immediately becomes terminal. Further catch-up callbacks do nothing: player, enemy, coins, score and immunity stop changing. Rendering and frame diagnostics continue so the window remains responsive. On R, all mutable entities are freshly built from the immutable default blueprint: health 3, immunity 0, score 0, four coins, original enemy position/direction, player at spawn with zero velocity. No held movement or buffered jump is applied on that frame.

Game owns state and reset coordination for now. This implements the approved explicit-state/replace-run strategy without moving already tested logic into a GameSession wrapper solely for this milestone. [ADR-007](../architecture/adr/007-run-state-ownership.md) records the incremental mapping and tradeoff. No new dependencies.

## Run and teach

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
.venv/bin/python -m tools.check_milestone9_native
```

VS Code: **Platform Adventure — Milestone 9**, F5. Click the window. Use A/D or arrows and Space; lose all health through enemy contact or the left pit. GAME OVER appears and the scene freezes. Press R to restore health, coins, score and enemy patrol. R during PLAYING is ignored; Escape exits in either state.

For live teaching, inspect GameState, Game.update's terminal guard, Game.process_frame, Game.restart/_start_run and the renderer overlay. A breakpoint at the lethal transition or `_start_run` shows the change. Physical keyboard/window controls and interactive debugger stepping remain owner review checks.

[Verification results](../testing/milestone-9-results.md). Stop for owner confirmation before Milestone 10.

## Owner review

Milestone 9 confirmed on 2026-11-27; Milestone 10 authorized. Victory limitations above describe the historical Milestone 9 build and are resolved by Milestone 10.
