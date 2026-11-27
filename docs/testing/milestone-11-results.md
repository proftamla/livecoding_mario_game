# Milestone 11 — Verification results

Date: 2026-11-27. Python 3.13.5 / Pygame 2.6.1, macOS ARM64. Automated and latest native checks passed; owner review pending.

## Automated checks

`.venv/bin/python -m pytest -q`: **171 passed**, retaining 145 previous cases plus 26 new parameterized cases in `tests/test_projectiles.py`. `.venv/bin/python -m pip check`: no broken requirements.

Preconditions: fresh Player/Level/Game unless stated. Targeted fixtures use authored or seeded enemy/solid/projectile geometry to isolate collision ordering. Native check below uses no teleports or seeded enemy states.

| Test ID | Requirement | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|
| TC-M11-001 | FR-016 | F edge then frames without fixed updates | One shot on next update | As expected after fix | Pass |
| TC-M11-002a–b | FR-016 | Face right/left, stop, fire | Correct spawn and velocity | As expected | Pass |
| TC-M11-003 | FR-016 | Repeated attempts through exact cooldown | Reject until 0.25 seconds | As expected | Pass |
| TC-M11-004 | FR-016 | Advance shot and retain old bounds | Horizontal motion, no gravity, immutable snapshot | As expected | Pass |
| TC-M11-005a–b | FR-016 | Fast crossing of one-pixel solid both ways | Shot consumed, no tunneling | As expected | Pass |
| TC-M11-006 | FR-016/007 | Sweep two enemies in reverse list order | Nearest removed, no points, no coin changes | As expected | Pass |
| TC-M11-007a–c | FR-016 | Wall before/after/tied with enemy | Nearest hit, solids win ties | As expected | Pass |
| TC-M11-008 | FR-016 | Two shots, two enemies | Each shot removes at most one | As expected | Pass |
| TC-M11-009 | FR-016 | Initial overlap and vertical tangency | Overlap hits, tangency misses | As expected | Pass |
| TC-M11-010 | FR-016 | Expiring/outside shots with distant enemy | Removed without hitting beyond lifetime | As expected | Pass |
| TC-M11-011a–c | FR-016 | Invalid step/cooldown time | ValueError | As expected | Pass |
| TC-M11-012 | FR-016/010 | Focus loss, then fall with active shot | Clear buffered fire and fall shots | As expected | Pass |
| TC-M11-013a–b | FR-016/012 | Terminal state with shot, then restart | Freeze shot/cooldown, reset all and restore enemy | As expected | Pass |
| TC-M11-014 | FR-016/010 | Shot kills overlapping enemy before contact | No player damage from removed enemy | As expected | Pass |
| TC-M11-015 | FR-016/013 | Fire from spawn then walk to goal | Enemy removed, victory still works | As expected | Pass |
| TC-M11-016 | FR-016 | SDL F press/hold/repeat/focus loss/reset | Fresh focused press only | As expected | Pass |
| TC-M11-017 | FR-016 | Press during cooldown, then wait | Consumed request, no delayed autofire | As expected | Pass |
| TC-M11-018 | FR-016/003 | Jump and fire together | Both edges honored | As expected | Pass |
| TC-M11-019 | FR-016 | Zero dt, then try firing with health 0 | No motion and no new shot | As expected | Pass |

## Bug management

BUG-M11-001 (medium): fire press lost across frames without fixed updates. Reproduce: process_frame(0, F), process_frame(0, neutral), then process_frame(FIXED_DT, neutral). Expected one shot; observed zero. Root cause: pending_fire was cleared for every InputFrame rather than only on focus loss. Fix: clear it inside the focus_lost branch, otherwise retain it until a simulation update consumes it. TC-M11-001 failed before the fix and passes afterward; TC-M11-012 verifies focus loss still clears it.

## Native system check

Command: `.venv/bin/python -m tools.check_milestone11_native`. Real Cocoa display and Game loop, posted SDL input events, no teleports. Checks right-facing shot, enemy removal with no score bonus, held-F suppression, left-facing shot, unused-shot cleanup, victory after defeat and fresh restart restoring the enemy/clearing shooting state. [Raw results](milestone-11-native-results.json).

Three initial probe attempts timed out because they required a visible right-going shot before progressing. The first two retained only timeout records ([attempt 1](milestone-11-native-attempt1.json), [attempt 2](milestone-11-native-attempt2.json)); their cause could not be established from those records alone. [Attempt 3](milestone-11-native-attempt3.json) added frame-state diagnostics: fire_pressed was true, cooldown had started, focus was active and the enemy was already gone before the first observed shot frame. This confirmed an observability defect in the probe: a shot can spawn and hit during catch-up updates between renders.

BUG-M11-002 (low, diagnostic only): the probe assumed every successful shot survives to rendering. Fix: observe the successful try_fire call without changing its behavior and use the longer left-going shot for the image. Normal rules, event handling and movement are unchanged. The corrected native run records spawn direction, enemy removal, hold behavior, the rendered left-going shot, cleanup, victory and reset. No teleport or health/enemy fixture was introduced.

![Captured native surface with an orange projectile](../screenshots/milestone-11-projectile.png)

This is a captured Pygame surface, not a desktop screenshot. Physical keys/window controls and interactive debugger stepping remain manual review items. Native input events do not certify physical input. Automated tests provide deterministic cooldown, wall, lifetime, terminal and priority coverage.

A fourth run reached stage 7 (movement to victory) but timed out without a final state snapshot; [attempt 4](milestone-11-native-attempt4.json) records this limit. Added per-stage logging and richer timeout diagnostics, without a production change. The latest run passed all seven stages and clean exit. The cause of the fourth timeout remains unconfirmed.

## Manual review and gate

Click the game window, press F, turn and fire again, test a platform blocking a shot, then win and restart. Verify no bonus score for enemy defeat and restored enemies after R. No confirmed unresolved game defect from these checks. Full project QA and final polish remain planned work. Await owner confirmation before Milestone 12.
