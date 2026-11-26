# Milestone 3 verification results

Date: 2026-11-26. Environment: macOS 26.5, ARM64, project Python 3.13.5, Pygame 2.6.1, SDL 2.28.4, pytest 8.3.5. No new dependencies.

## Automated checks

Command: `.venv/bin/python -m pytest -q`.
Result: **35 passed** (14 existing regression cases plus 21 new movement/input/integration cases). Dependency check: no broken requirements.

| Test ID | Requirement | Description | Preconditions | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| M3-001 | FR-002, NFR-001 | Left/right distance and fixed Y | Player at spawn; no display | Move left and right for a known duration | Signed distance = speed × seconds; Y unchanged | Both directions match | Pass |
| M3-002 | FR-002 | Release stops | Moving Player | Apply neutral input for a step | Same X and zero velocity | Expected X and velocity | Pass |
| M3-003 | FR-002 | Whole-body window boundaries | Player at spawn | Move outward for 10 seconds in each direction; reverse | Clamp X to 0/920, zero outward velocity, move away on reverse | Both edges and reversals correct | Pass |
| M3-004 | FR-002, NFR-001 | Render-rate independence | Game with fixed-step timing | Submit 1 second at 30, 60, 144 render frames | 300px rightward movement and 120 updates each | All 3 schedules match | Pass |
| M3-005 | FR-002, NFR-004 | Stall and release | Game at spawn | Submit 5-second stall with right input, then neutral frame | Only 30px displacement from capped 0.1s; no movement after release | Expected cap and stop | Pass |
| M3-006 | FR-002 | Key mappings and release | Dummy SDL display, empty queue | Post each of Left, Right, A, D; poll held state; release | -1/+1 mapping, sustained hold, release to neutral | All 4 mappings pass | Pass |
| M3-007 | FR-002 | Opposite and alias keys | Same queue setup | Hold Left+D; release D; hold Left+A and release individually | Opposites cancel; aliases do not double speed or release each other | Expected logical direction | Pass |
| M3-008 | FR-002 | Key-repeat handling | Same queue setup | Repeated KEYDOWN then one KEYUP | One held direction; neutral on release | No duplicate-key state | Pass |
| M3-009 | FR-002, NFR-004 | Focus recovery | Movement held | Post focus loss, ignored unfocused press, focus gain, fresh press | Stop, no stale resume, fresh focused press moves | Expected sequence | Pass |
| M3-010 | Milestone scope | Unrelated/jump keys | Neutral input | Post Space and Up | No horizontal direction or jump behavior introduced | Neutral direction | Pass |
| M3-011 | FR-015 | Exit while unfocused | Dummy window and focus loss | Post QUIT or Escape | Quit request survives focus state | Both pass | Pass |
| M3-012 | FR-002/015 | Input-to-render pipeline and quit priority | Dummy window; deterministic 100ms clock | Right KEYDOWN, release, then Left+QUIT | First frame moves 30px, second stops; no update/render after quit | Exact position/velocity snapshots match | Pass |
| Regression | Existing milestone requirements | Lifecycle and loop timing | Existing test fixtures | Run prior 14 cases with updated renderer signature | Existing behaviors remain intact | 14 pass | Pass |

## Native local test

Command: `.venv/bin/python -m tools.check_milestone3_native`.
The real Cocoa window, real clock, SDL event queue, InputManager, Game, Player and Renderer run together. The probe posts scripted events; it does not simulate physical hardware key presses. Keep focus on its window when reproducing it.

| Test ID | Requirement | Description | Preconditions | Steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| M3-N01 | FR-002 | Native input/rendering path | macOS Cocoa, no dummy driver | Run warmup, Right, opposite keys, Left, release, D, focus loss, focus gain+A, right edge, left edge | All 10 stages match direction/stop/boundary expectations; Y unchanged | All 10 passed; right edge X=920; left edge X=0; Y=350 throughout | Pass |
| M3-N02 | FR-015 partial | Native cleanup | Same run | Probe posts QUIT after final stage | Return and release display | Display uninitialized after return | Pass |
| M3-M01 | FR-002/015 | Physical key and close-button review | Game window focused | Hold/release Left/Right/A/D; try opposite keys and focus change; Escape or close | Matches control instructions | Not exercised by physical UI automation | Not run |
| M3-M02 | NFR-008 partial | Debugger stepping | VS Code configuration | F5, breakpoint in poll/move, step/continue | Observe direction and X | Configuration updated; stepping not verified | Not run |

[Raw native observations](milestone-3-native-results.json) record each stage and explicitly mark physical input as not tested. This is behavioral smoke evidence, not a repeat of the full-game performance benchmark.

## Screen evidence

![Milestone 3 player](../screenshots/milestone-3-player.png)

Captured native display surface while the D alias moved the player right. This is not a desktop screenshot. The outline is a visual guide, not a collision platform.

## Defects, limits and gate

No confirmed source defect from these checks. Physical keyboard/window interaction remains a review item. FR-002 has automated and scripted native evidence; the full game and future states remain outside this slice. No jumping/gravity/platform collision is implemented. Milestone 2 is confirmed. Wait for owner confirmation of Milestone 3 before Milestone 4.
