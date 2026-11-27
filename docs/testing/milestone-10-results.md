# Milestone 10 — Verification results

Date: 2026-11-27. Python 3.13.5 / Pygame 2.6.1, macOS ARM64. Automated/native checks passed; owner review pending.

## Automated and regression checks

`.venv/bin/python -m pytest -q`: **145 passed**, including 132 previous cases plus 13 new parameterized cases in `tests/test_goal.py`. `.venv/bin/python -m pip check`: no broken requirements.

Precondition: fresh Game unless stated. Near-goal tests place an immutable goal around the default player; priority tests seed an enemy/health or fall position to isolate the behavior. Default-layout reachability also uses normal movement without seeded positions.

| Test ID | Requirements | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|
| TC-M10-001 | FR-013 | Overlap exit while four coins remain | WON without needing coins | As expected | Pass |
| TC-M10-002a–c | FR-009/013 | Horizontal/vertical tangency or distance | Stay PLAYING | As expected | Pass |
| TC-M10-003 | FR-013 | Run custom level with no goal | No false victory | As expected | Pass |
| TC-M10-004a–b | FR-009/010/013 | Same-step enemy/goal contact at health 1 or 2 | Lethal hit → GAME_OVER; nonlethal hit → WON | As expected | Pass |
| TC-M10-005 | FR-006/007/013 | Collect coin and enter goal in same step | Points awarded before WON | As expected | Pass |
| TC-M10-006 | FR-010/013 | Fall then respawn at goal | No victory on fall step; eligible next step | As expected | Pass |
| TC-M10-007 | FR-013 | Win first step of catch-up frame then send movement/jumps | All gameplay frozen, backlog cleared | As expected | Pass |
| TC-M10-008 | FR-012 | R from modified victorious run with stale input/time | Fresh health, score, coins, enemy, player, goal and input/timer | As expected | Pass |
| TC-M10-009 | FR-013 | Walk right through default scene | Reach exit alive with coins remaining | As expected | Pass |
| TC-M10-010 | FR-012/014 | Real loop, seeded goal overlap, SDL R, quit | Render PLAYING → WON → fresh PLAYING; clean exit | As expected | Pass |

## Native system check

`.venv/bin/python -m tools.check_milestone10_native`: real Cocoa window, game loop, renderer and SDL input. Four stages passed: fresh level with exit, reach exit alive with coins remaining, frozen victory scene, then R restoring the initial run and clearing old input/time. Clean display shutdown. No health/position fixtures or teleports. Inputs are posted SDL events, not certified physical key presses.

[Raw results](milestone-10-native-results.json)

![Captured native surface showing the exit](../screenshots/milestone-10-exit.png)

![Captured native victory surface](../screenshots/milestone-10-victory.png)

These are Pygame surface captures, not desktop screenshots. Visually review flag, victory overlay, final score and restart instructions.

## Manual review and remaining work

Reach the green flag while alive, confirm YOU WIN and frozen motion, then press R and verify 3 health, score 0, four coins, original player/enemy positions and the exit. Try Escape from victory. Physical keys/window controls and interactive debugger stepping remain owner review items. Earlier game-over and damage regressions pass; historical native probes retain earlier scene expectations and are not all recertified for victory.

No confirmed new game defect from these checks. This completes the basic playable route through winning, but full project QA, compatibility claims, polish, documentation completion and GitHub publication still require their planned checks. Milestone 11 optional projectiles have not been implemented. Await owner confirmation before proceeding.
