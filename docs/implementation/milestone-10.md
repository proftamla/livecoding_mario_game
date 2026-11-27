# Milestone 10 — Goal and winning state

Date: 2026-11-27. Owner confirmed Milestone 9 and authorized Milestone 10. Implemented and tested; await confirmation before Milestone 11 (optional projectile mechanics).

## Objective and requirements

FR-013 / US-008: reaching the exit alive displays victory and stops active gameplay; all coins are not required. Complete the goal portion of FR-009, victory portion of FR-014 and restart-from-victory portion of FR-012. Keep enemy damage, falls, coins, game over and restart regressions intact.

## Steps and modules

1. `src/entities/goal.py`: immutable Goal with AABB bounds, independent of Pygame. It is a trigger and never added to solid geometry.
2. `src/levels/definition.py`: optional goal data for reusable/custom fixtures; default exit at (880,326), size 40×80. `src/levels/level.py` shares the immutable goal from the blueprint.
3. `src/game/state.py`: introduce WON. `Game.update` checks goal overlap after fall/coins/damage and only if alive and no fall occurred that step. Lethal damage wins priority over victory. Nonlethal damage can coexist with winning.
4. `Game.restart` accepts GAME_OVER or WON and uses the existing fresh-run reset. The common non-PLAYING update guard freezes either outcome without changing input/render/quit handling.
5. `src/ui/renderer.py`: green flag inside the exit trigger rectangle, YOU WIN overlay with final score and R/Escape instructions. It reads Goal and state without mutation. Update the window and VS Code labels and renderer observers.
6. Add tests, native-window checks, screenshots, documentation and UML; reopen a fresh game and stop for review.

## Design decisions

The rectangle visible around the flag is the trigger's exact geometry, so the visual and overlap test agree. Edge tangency alone does not win; positive AABB overlap does. Goal is optional for focused test/custom scenes; the playable default has one reachable exit. The 40-pixel exit width exceeds the 2.5-pixel horizontal movement per fixed update, consistent with the authored trigger-size contract.

Update order remains: immunity → player physics → enemy patrol → fall → coins → enemy damage → terminal outcome. A fall skips other triggers even if its respawn happens at a goal. Coin collection completes before checking victory, and victory never requires clearing coins. Game continues owning state as recorded in ADR-007; no GameSession rewrite or new dependencies were introduced.

## Run and live demonstration

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
.venv/bin/python -m tools.check_milestone10_native
```

VS Code: **Platform Adventure — Milestone 10**, F5. Click the game window. Move right with D/right arrow toward the green flag. A direct ground route is reachable with health remaining; Space can help avoid enemy contact. Coins are optional. YOU WIN freezes the scene; R restores the full initial run. Escape exits in all states.

Teach Goal data, update priority, shared terminal guard and Renderer overlay. Inspect the victory transition with a breakpoint. Interactive debugger stepping and physical keyboard/window controls remain manual review checks.

[Results](../testing/milestone-10-results.md). Await confirmation before Milestone 11; projectiles remain optional and outside the original MVP.

## Owner review

Milestone 10 confirmed on 2026-11-27; optional Milestone 11 authorized. Prior future-work statements are historical.
