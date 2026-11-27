# Milestone 7 — Patrolling enemies

Date: 2026-11-27. Owner confirmed Milestone 6 and authorized Milestone 7. Implemented and tested; awaiting confirmation before Milestone 8 (lives and health).

## Objective

Implement FR-008 / US-005: at least one enemy patrols between defined limits and reverses. Retain movement, jumps, solids and coins. Enemy contact damage, immunity, health and game over are later milestones; the player can currently pass through the enemy without damage.

## Steps and affected modules

1. `src/entities/enemy.py`: frozen EnemyDefinition validates finite geometry, positive speed/size, valid limits and direction. Mutable Enemy owns current X/direction; frozen EnemyView supplies display geometry. No Pygame dependency.
2. `src/levels/definition.py`: immutable enemy definitions. One 36×32 enemy starts at (560,374), moves at 90 pixels/second, and patrols with its left edge between X=520 and X=640. The whole body stays on safe ground and clear of platform solids.
3. `src/levels/level.py`: creates fresh Enemy instances for every new level. Blueprint data is never changed by a run.
4. `src/game/game.py`: steps enemies after player physics and before coin collection at the existing 120 Hz simulation rate.
5. `src/ui/renderer.py`: reads EnemyView values and draws a red rectangle with a directional eye. It never advances the patrol. Window and VS Code launch labels identify Milestone 7.
6. Add automated tests, native-window evidence, documentation and updated UML. Stop before health work.

## Design decision

Follow the approved clamp-and-reverse patrol: X += direction × speed × dt; clamp at the reached endpoint and face inward. Excess distance in the boundary step is discarded. This is deliberate, simple behavior; arbitrary large steps do not model multiple bounces. Normal fixed steps move only 0.75 pixels. Limits describe the left edge, not the body's outer edge. Enemies follow safe authored horizontal paths without gravity, pathfinding or player-style solid resolution. Zero time makes no change; negative or nonfinite time is rejected.

Keeping authored data, mutable state and the display snapshot separate follows the existing level/render architecture and prepares fresh-run behavior for the later restart milestone. There are no new dependencies.

## Run, teach and review

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
.venv/bin/python -m tools.check_milestone7_native
```

In VS Code select **Platform Adventure — Milestone 7**, then F5. Explain EnemyDefinition, Enemy.step, Game.update, and Renderer.draw in that order. A breakpoint in Enemy.step exposes position, direction and endpoint conditions. Interactive debugger stepping remains a manual review check.

Watch the red enemy walk right, turn left, then turn right. Use A/D or arrows and Space; collect coins as before. Contact has no damage response yet, as stated in the game HUD.

[Verification results](../testing/milestone-7-results.md). Await owner confirmation before Milestone 8.

## Owner review

Milestone 7 confirmed on 2026-11-27; Milestone 8 authorized. Original gate above is historical.
