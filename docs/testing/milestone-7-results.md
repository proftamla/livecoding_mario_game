# Milestone 7 — Verification results

Date: 2026-11-27. Python 3.13.5 / Pygame 2.6.1, macOS ARM64. Automated and native checks passed; owner review pending.

## Automated and regression checks

`.venv/bin/python -m pytest -q`: **102 passed**, including 82 previous cases and 20 new parameterized cases in `tests/test_enemies.py`. `.venv/bin/python -m pip check`: no broken requirements.

Default unit precondition: enemy starts at X=560, Y=374, patrol limits 520–640, speed 90. Each parameterized variant is a separate case.

| Test ID | Requirement | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|
| TC-M7-001a–b | FR-008 | Step 0.1 seconds in each direction | Move 9 pixels with unchanged Y | As expected | Pass |
| TC-M7-002a–d | FR-008 | Reach/overshoot each endpoint; step again | Clamp, reverse, then move inward | As expected | Pass |
| TC-M7-003 | FR-008 | Run 2,400 fixed updates | Stay in limits, reach both ends and face both directions | As expected | Pass |
| TC-M7-004 | FR-008 | Step zero time at endpoint | No motion or reversal | As expected | Pass |
| TC-M7-005a–c | FR-008 | Supply negative/infinite/NaN time | Reject with ValueError | As expected | Pass |
| TC-M7-006a–f | FR-008 | Supply invalid limits/start/speed/direction/size/coordinate | Reject invalid blueprint | As expected | Pass |
| TC-M7-007 | FR-008 | Advance one of two fresh levels | Independent enemies; blueprint and fresh starts unchanged | As expected | Pass |
| TC-M7-008 | FR-008/002/007 | Run game updates with no input | Enemy moves; player and score remain unchanged | As expected | Pass |
| TC-M7-009 | FR-008 | Capture view then advance enemy | Old snapshot unchanged | As expected | Pass |

## Native system check

`.venv/bin/python -m tools.check_milestone7_native`: real Cocoa display, real fixed-step Game loop and renderer. Three stages passed: right-end reversal, left-end reversal, then scripted player movement and coin collection (10 points, three coins remaining). Bounds checked on every rendered frame; clean display shutdown. Endpoint reversal is observed through inward direction because rendering can occur after the exact endpoint update. Exact endpoint positions are covered by unit tests.

[Raw results](milestone-7-native-results.json)

![Rendered native game surface showing the red patrolling enemy](../screenshots/milestone-7-enemy.png)

The screenshot is a captured Pygame surface, not a desktop capture. Native movement input uses scripted SDL events, not physical keyboard presses; no teleports or seeded player fixtures.

## Manual review and scope limits

Watch both turns, move and jump with physical keys, and collect coins. Check the red shape and direction eye are visible and the HUD stays clear. Physical keys, window buttons and interactive debugger stepping remain owner review items. No confirmed new bug found. Enemy damage, health, immunity, enemy defeat and game-over are not implemented in this milestone. FR-009 enemy damage acceptance remains pending Milestone 8.

Stop for confirmation before Milestone 8.

## Diagnostic compatibility fix

BUG-M7-001 (low severity, diagnostic tools only): invoking the older Milestone 3/4 native probes with the current Game renderer call would raise a positional-argument TypeError. Their draw methods still accepted only three arguments, while forwarding newer state names that were not in scope. Updated both signatures and forwarding to accept platforms, coins, score and enemies. Current lifecycle integration tests verify the new rendering contract; the historical probes were syntax-checked but their old stage expectations were not rerun or recertified for the current scene.
