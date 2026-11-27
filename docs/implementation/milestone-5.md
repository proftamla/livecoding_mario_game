# Milestone 5 — Platforms and collision detection

Status: implemented and locally tested; awaiting owner confirmation before Milestone 6.
Date: 2026-11-26. Owner said “let's proceed with next the milestone” after the Milestone 4 review; this confirms Milestone 4 and authorizes Milestone 5.

## Objective and scope

Implement FR-005 platform interaction and the solid-surface portion of FR-009 collision detection. Retain FR-002 horizontal movement, FR-003 jumping, FR-004 gravity and FR-015 exit behavior. Coins, score, enemies and other trigger collisions remain future milestones. FR-009 is not fully accepted for the complete game yet.

## Steps performed

1. Recorded the milestone confirmation and reviewed the existing motion code.
2. Introduced immutable AABB geometry, Platform surfaces, LevelDefinition and Level ownership.
3. Replaced scalar floor/window clamping with CollisionManager and axis-separated solid motion.
4. Added ground, side solids and two raised platforms to the authored scene.
5. Tested fast crossings, landing, sides, head contact, edges, corners, decimal coordinates, spawn safety and normal jump reachability.
6. Reproduced and fixed a fractional-contact rounding bug; retained its regression check.
7. Ran ten native Cocoa stages and saved raw results and the rendered screen.
8. Updated VS Code, UML, README and handbook; stopped before Milestone 6.

## Scene and controls

The window remains 960×540. Ground is a solid rectangle starting at Y=406. Raised surfaces are at (160,326,160,18) and (680,326,160,18), both 80 pixels above ground. Side solids preserve horizontal world boundaries; there is no ceiling or pit in this review scene.

Use arrows or A/D to move and Space to jump. Approach a platform, then jump toward it. For the right platform, X≈620 is a convenient take-off position. Its top supports the player at Y=270. Walking off an edge removes support and gravity returns the player to ground at Y=350.

Platforms are fully solid: landing from above stops descent, side contact stops horizontal movement, and hitting an underside stops upward velocity. Jumping through a platform is not allowed. Holding Space still does not automatically jump again on landing.

## Collision contract

- Coordinates remain floats; rendering rounds only when drawing.
- Resolve X first, using current Y overlap, then apply gravity and resolve Y using the resolved X.
- For each axis, compare the previous leading edge and intended destination with solid faces. Clamp to the nearest crossed face; solid iteration order does not determine the result.
- On blocked X, set vx=0. On blocked Y, set vy=0; grounded becomes true only for downward contact.
- Recompute grounded each step. Exact edge tangency does not provide support or block walking along a platform top.
- A 1e-9 pixel tolerance distinguishes arithmetic roundoff at contact from penetration. It is many orders smaller than a visible pixel.
- This is swept motion along each separated axis, not a general continuous rigid-body solver. Supported scenarios use static, axis-aligned rectangles and non-penetrating initial positions.
- Level construction rejects a spawn inside solid geometry. A spawn with no support starts airborne; immutable blueprints build fresh mutable players.

## Modules and changes

| File | Responsibility |
|---|---|
| src/systems/geometry.py | Frozen AABB and shared contact tolerance |
| src/entities/platform.py | Frozen solid bounds and display label |
| src/levels/definition.py | Immutable spawn and surface blueprint; default authored scene |
| src/levels/level.py | Own player/platforms; validate spawn and compute initial support |
| src/systems/collision.py | Find nearest crossed face and resolve one movement axis |
| src/systems/physics.py | Select horizontal velocity, resolve X, apply gravity, resolve Y and update support |
| src/entities/player.py | Horizontal velocity selection and existing jump/snapshot behavior; no direct window clamp |
| src/game/game.py | Level owns Player; Game.player exposes that same instance for updates/helpers |
| src/ui/renderer.py | Draw level surfaces; keep diagnostic text clear of the play area |
| tests/test_collision.py | 24 new behavior cases, including parameterized direction/order checks |
| tests/test_player.py, tests/test_jumping.py | Prior regression fixtures now supply explicit solid geometry |
| tests/test_game_loop.py, tests/test_window.py | Preserve integration/lifecycle coverage with the surfaces render argument |
| tools/check_milestone5_native.py | Native game-loop/input/render checks; controlled contact fixtures for targeted cases |
| .vscode/launch.json | Milestone 5 launch name; same environment/module |

The provisional Milestone 4 floor branch has been removed. GROUND_Y now describes authored geometry, not a physics special case. Level ownership follows the approved architecture; the blueprint is passive data and Level.from_definition centralizes construction/spawn validation instead of a separate blueprint build method; immutable platform data is shared safely between fresh runs. No new dependencies were installed.

## Run, debug and test

From the repository root:

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
.venv/bin/python -m tools.check_milestone5_native
```

In VS Code choose **Platform Adventure — Milestone 5**, then F5. Breakpoints in CollisionManager.move_and_resolve or PhysicsSystem.step_player show candidate faces, resolved positions and grounded state. Interactive stepping and physical keyboard/window actions remain manual review items.

The native check requires Cocoa and a focused window. The first six stages use normal scripted input from spawn. Head/side/drop stages use explicit test fixtures to isolate contact conditions; these fixtures are not teleport controls in the game.

## Verification and gate

74 automated tests passed, retaining the earlier 50 cases with updated geometry/render interfaces. All ten native stages passed with clean exit. [Full results and bug record](../testing/milestone-5-results.md) include limits and evidence. Stop for owner confirmation before Milestone 6: coins and score.

## Owner review

Milestone 5 confirmed on 2026-11-27; Milestone 6 authorized. The original status above records the previous review gate.
