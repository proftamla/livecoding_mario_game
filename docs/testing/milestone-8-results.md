# Milestone 8 — Verification results

Date: 2026-11-27. Python 3.13.5 / Pygame 2.6.1, macOS ARM64. Automated/native checks passed; owner review pending.

## Automated and regression checks

`.venv/bin/python -m pytest -q`: **119 passed**, retaining 102 previous cases plus 17 new cases in `tests/test_health.py`. `.venv/bin/python -m pip check`: no broken requirements.

Preconditions: fresh Player/Level with three health and no immunity, unless steps specify damage or a fixture. Coin/enemy/fall positions are seeded only in targeted automated logic tests.

| Test ID | Requirements | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|
| TC-M8-001 | FR-010/014 | Construct player and view | Health 3, immunity 0 | As expected | Pass |
| TC-M8-002 | FR-010 | Hit, run 119 fixed timer steps, attempt hits, then final step | One point initially; immune until 1 second; damage allowed at expiry | As expected | Pass |
| TC-M8-003 | FR-010 | Apply 20 bypassed hits | Health stops at 0 | As expected | Pass |
| TC-M8-004a–c | FR-010 | Negative/infinite/NaN timer step | ValueError | As expected | Pass |
| TC-M8-005 | FR-010/014 | Snapshot while immune then expire timer | Timer clamps to 0; snapshot unchanged | As expected | Pass |
| TC-M8-006 | FR-009/010 | Overlap two enemies and repeat contact | Only one point lost | As expected | Pass |
| TC-M8-007 | FR-009 | Tangency with enemy | No damage | As expected | Pass |
| TC-M8-008 | FR-010 | Fall while immune with saved coin progress | One point lost, spawn/motion reset, fresh immunity, progress preserved | As expected | Pass |
| TC-M8-009 | FR-009/010 | Player top just above fall boundary | No fall yet | As expected | Pass |
| TC-M8-010 | FR-010 | Fall with one health, repeat | Zero health, no respawn, no negative health | As expected | Pass |
| TC-M8-011 | FR-010 | Damage one of two fresh levels | Other level starts at 3, no immunity | As expected | Pass |
| TC-M8-012 | FR-006/009/010 | Update with coin and enemy overlap | Coin awards points before one damage | As expected | Pass |
| TC-M8-013 | FR-009/010 | Fall with coin/enemy at respawn | Only fall damage; other triggers skipped this step | As expected | Pass |
| TC-M8-014 | FR-010 | Fall from custom unsupported spawn | Restore authored spawn without false grounding | As expected | Pass |
| TC-M8-015 | FR-002/010 | Walk left from default spawn into pit | Lose one point, respawn and preserve collected coin | As expected | Pass |

## Native system check

`.venv/bin/python -m tools.check_milestone8_native`: real Cocoa game window and fixed-step loop. Five stages passed: initial health 3, enemy hit to 2 with immunity, health stable during immunity, left-pit fall to 1 with respawn and 20 points preserved, immunity expiry without further damage. Clean display shutdown.

The check posts SDL input events and uses no teleports. This verifies model/render integration rather than certifying physical keyboard operation or an exact input trajectory; the observed contact was airborne. Timing-sensitive immunity and multiple-contact rules also have deterministic automated checks.

[Raw results](milestone-8-native-results.json)

![Captured native surface: health 2, active immunity and gold player](../screenshots/milestone-8-health.png)

This is a Pygame surface capture, not a desktop screenshot. Visually checked: health/score readable, gold immunity cue visible, left pit exposed and HUD clear of play area.

## Review and milestone boundary

Use physical keys to approach the enemy, observe immunity, then walk into the left pit. Confirm preserved score and fresh position on nonlethal fall. Physical keys/window buttons and interactive debugger stepping remain manual review items. No confirmed new defect found.

Zero health is clamped, but game-over/stopping updates and restart remain Milestone 9. A lethal fall therefore leaves the player below the viewport until exit/relaunch in this intermediate build. FR-011/012 are not accepted yet. Historical diagnostic scripts preserve earlier scene expectations and are not recertified for the new pit or damage rules.

Await owner confirmation before Milestone 9.
