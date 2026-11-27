# Milestone 6 — Verification results

Date: 2026-11-27. Python 3.13.5 / Pygame 2.6.1, macOS ARM64. Status: passed automated and native checks; owner review pending.

## Automated and regression tests

Command: `.venv/bin/python -m pytest -q` — **82 passed** (74 existing plus 8 new parameterized cases). `.venv/bin/python -m pip check` — no broken requirements. Tests isolate logic from rendering where possible; existing lifecycle/render integration checks forward the new coin and score arguments.

Precondition for logic cases: fresh level at the default spawn unless stated. Tests in `tests/test_coins.py`:

| Test ID | Requirements | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|
| TC-M6-001 | FR-006/007 | Overlap one coin; collect repeatedly | Removed once; score remains 10 | As expected | Pass |
| TC-M6-002 | FR-006/007 | Overlap two coins with another distant | Both removed; distant retained; 20 points | As expected | Pass |
| TC-M6-003a–c | FR-006/009 | Test horizontal/vertical tangency and distance | No collection or points | As expected | Pass |
| TC-M6-004 | FR-007 | Collect in one of two levels; construct another | Other runs and blueprint unchanged; fresh score 0 | As expected | Pass |
| TC-M6-005 | FR-006/007/009 | Run fixed updates moving through ground coin | Score 10; movement not blocked; no duplicate points | As expected | Pass |
| TC-M6-006 | FR-006/007 | Approach and jump onto right platform | Ground and raised coins award total 20 | As expected | Pass |

## Native system check

Command: `.venv/bin/python -m tools.check_milestone6_native` — Cocoa window, real game loop, input manager, physics and renderer. Five stages passed: ground coin (10), right platform (20), left ground (30), left platform (40), stable score after collection (40). All coins gone; clean display shutdown. Uses scripted SDL key events, not physical keyboard presses; no teleports or seeded player fixtures.

[Raw results](milestone-6-native-results.json)

![Rendered native surface: score 20 and two coins remaining](../screenshots/milestone-6-coins.png)

The image is a captured Pygame surface, not a desktop screenshot. Visually reviewed: gold coins and score readable; HUD clear of the play area.

## Manual review and limitations

Click the fresh game window, move with arrows/A/D and jump with Space. Collect all four coins and confirm 40 points. Revisit collected positions and confirm the score does not grow. Exit and relaunch to confirm zero score and four coins. Physical keyboard/window close and debugger stepping need owner review; automated SDL events do not certify these interactions. Restart-key, enemy and victory acceptance remain later milestones. No confirmed new defect found in these checks.

Milestone 5 is confirmed. Stop for owner confirmation before Milestone 7.
