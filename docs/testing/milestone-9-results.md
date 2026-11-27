# Milestone 9 — Verification results

Date: 2026-11-27. Python 3.13.5 / Pygame 2.6.1, macOS ARM64. Automated and native checks passed; owner review pending.

## Automated and regression checks

`.venv/bin/python -m pytest -q`: **132 passed**, retaining 119 prior cases and adding 13 cases in `tests/test_game_over.py`. `.venv/bin/python -m pip check`: no broken requirements.

Preconditions: fresh Game unless specified. Targeted lethal-contact/fall fixtures set player health to one and position an enemy or player for the isolated trigger; the native check below uses ordinary movement.

| Test ID | Requirements | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|
| TC-M9-001a–b | FR-011 | Lethal enemy contact or fall | Immediate GAME_OVER, health 0, no pending jump | As expected | Pass |
| TC-M9-002a–b | FR-011 | Process 120 terminal frames and direct updates | All gameplay frozen; frame rendering path remains active | As expected | Pass |
| TC-M9-003 | FR-011 | Lethal first step of catch-up frame | Only one gameplay update; accumulator cleared | As expected | Pass |
| TC-M9-004 | FR-007/012 | Restart modified terminal run with old elapsed/input | New entities, original health/coins/enemy/score/spawn; no stale movement or timer | As expected | Pass |
| TC-M9-005 | FR-012 | Request restart during play | Existing level/progress retained | As expected | Pass |
| TC-M9-006 | FR-011/012 | Five death/restart cycles | Consistent fresh-run values each cycle | As expected | Pass |
| TC-M9-007 | FR-012 | Press/hold/repeat/release/repress R through SDL queue | Fresh press edge only | As expected | Pass |
| TC-M9-008 | FR-012 | Focus loss and unfocused R | Cancel/ignore restart until fresh focused press | As expected | Pass |
| TC-M9-009 | FR-011/012/014 | Real loop renders play, seeded death, then SDL R | PLAYING → GAME_OVER → fresh PLAYING, clean exit | As expected | Pass |
| TC-M9-011 | FR-012 | Restart then send OS repeats for held controls | No movement/jump/restart until fresh press | As expected | Pass |
| TC-M9-010 | FR-012/015 | Queue R and QUIT in terminal loop | Quit takes priority; no restart or further rendering | As expected | Pass |

## Native system check

`.venv/bin/python -m tools.check_milestone9_native`: real Cocoa display and game loop, scripted SDL input, no teleports or seeded health. Six recorded stages passed: falls to health 2, 1 and 0; frozen game-over scene; R restoring a fresh run and clearing old input; R ignored during play. Clean display shutdown. The native check covers lethal falling; lethal enemy contact is separately covered by automated integration tests.

[Raw results](milestone-9-native-results.json)

![Captured native game-over surface](../screenshots/milestone-9-game-over.png)

![Captured native fresh run after R restart](../screenshots/milestone-9-restart.png)

These are Pygame surface captures, not desktop screenshots. Check overlay readability and restored health/score/coins. Physical keyboard/window operation and interactive debugger stepping remain manual review items; posted SDL events do not certify physical input.

## Review and limits

Move into the left pit three times, observe game over and frozen gameplay, then press R. Verify 3 health, score 0, four coins and the original enemy patrol. Try R during play and Escape during game over. Goal, victory and restart from victory remain Milestone 10. No confirmed new game defect from these checks.

Await owner confirmation before Milestone 10.

## Bug fixed during verification

BUG-M9-001 (medium): after a restart cleared held keys, an OS-generated movement repeat could restore a previously held direction. Reproduce by holding D through restart, then delivering a repeated D keydown. Expected neutral input until a fresh press; the prior input translator accepted the repeat. Root cause: it treated orphan repeated movement events as initial presses. Fix: ignore repeated keydowns for controls absent from held_keys. TC-M9-011 reproduces this event sequence and verifies fresh presses still work; the existing repeat test now begins with a real initial press. Focus-loss clearing benefits from the same rule.
