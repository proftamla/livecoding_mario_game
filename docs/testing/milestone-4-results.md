# Milestone 4 verification results

Date: 2026-11-26. Local environment retained: macOS 26.5 / ARM64, Python 3.13.5, Pygame 2.6.1, SDL 2.28.4, pytest 8.3.5. Other operating systems are not verified.

## Automated checks

Command: `.venv/bin/python -m pytest -q`. Actual result: **50 passed**, including the prior 35 regressions and 15 new parameterized checks.

| Test ID | Requirement | Description | Preconditions | Steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| M4-001 | FR-003 | Grounded jump and airborne rejection | Player initially grounded | Request jump, set known airborne velocity, request again | Upward impulse once; second request cannot reset velocity | Expected impulse and rejection | Pass |
| M4-002 | FR-004 | Gravity on unsupported body | Player above floor, ungrounded | Advance 2 fixed steps | Positive and increasing downward speed/displacement | Expected acceleration | Pass |
| M4-003 | FR-004 | Terminal fall speed | Body high above floor, near maximum speed | Advance one fixed step | Speed capped at 900 px/s | Expected cap | Pass |
| M4-004 | FR-003/004 | Complete arc and stable floor rest | Grounded player and PhysicsSystem | Jump; run 240 fixed steps | Rise 80–110px, descend, land, no floor penetration or jitter | Arc, descent and stable rest verified | Pass |
| M4-005 | FR-003, NFR-001 | Input survives no-update frames | Game with fresh timing | Submit jump edge at zero elapsed; neutral zero frame; one fixed step | Buffered jump consumed once when update occurs | Expected upward motion and cleared buffer | Pass |
| M4-006 | FR-003 | Reject airborne edge before same-frame landing | Player just above floor and ungrounded | Submit jump plus 0.1s catch-up | Request rejected once; landing cannot cause delayed jump | Grounded after catch-up | Pass |
| M4-007 | FR-003, NFR-004 | Focus clears pending jump | Buffered edge, no update yet | Submit focus_lost and fixed step | Buffer cleared and no jump | Grounded and buffer cleared | Pass |
| M4-008 | FR-002/003/004, NFR-001 | Mid-flight render-rate independence | Game at spawn | Move right and jump for 0.5s at 30/60/144 render FPS | Same position/velocity after 60 updates | X=610, Y=278.75, vy=300 for all 3 | Pass |
| M4-009 | FR-003 | Space is an edge, not hold/repeat | Dummy SDL queue | Press, hold, repeat, release, press | One initial edge; fresh edge only after release | Expected translation | Pass |
| M4-010 | FR-003 | Focus and repeat-only jump suppression | Dummy SDL queue | Send repeat-only Space and Space followed by focus loss | No fresh jump edge | Expected suppression/clear | Pass |
| M4-011 | FR-003/004 | Input through landing and fresh jump | Real adapter, dummy display, deterministic clock | Hold Space through landing; then release+press; quit | Land without autojump; fresh press starts next jump | Expected render snapshots | Pass |
| Regression | Existing milestone scope | Previous controls/timing/lifecycle | Existing fixtures | Run prior 35 tests | Behavior remains intact | 35 pass | Pass |

## Native Cocoa check

Command: `.venv/bin/python -m tools.check_milestone4_native`.

| Test ID | Requirement | Description | Preconditions | Steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| M4-N01 | FR-003/004 | Native jump/input/rendering path | Cocoa desktop, real clock and adapter | Warmup, jump, airborne repress, hold through landing, rest, fresh jump+D, release/land | All 7 stages match expected grounded/airborne behavior | Diagnostic rerun: all 7 pass; active input focus recorded for each stage | Pass on rerun |
| M4-N02 | FR-015 partial | Native cleanup | Same probe | Post QUIT at completion | Release display | clean_exit=true | Pass |
| M4-M01 | FR-003/004/015 | Physical input review | Focused game window | Press/hold/release Space, jump while moving; close/Escape | Behavior matches controls | Not exercised through physical UI automation | Not run |
| M4-M02 | NFR-008 partial | Interactive stepping | VS Code launch config | Breakpoint at jump/gravity/landing; step and continue | Inspect state transitions | Instructions/configuration provided; not manually verified | Not run |

See [final native observations](milestone-4-native-results.json). These use posted SDL events, not physical hardware input. No full-game performance acceptance is claimed.

## Investigated native check failure — CHECK-M4-001

- Description: first run's fresh-jump-with-horizontal-movement stage remained grounded at X=460 instead of jumping/moving.
- Severity: medium verification failure; not established as a game defect.
- Reproduction: run the native probe; the first attempt failed 1 of 7 stages. All other stages and cleanup passed.
- Expected: fresh Space+D produces upward and rightward motion.
- Actual: no displacement in the failed stage. [First-attempt observations](milestone-4-native-attempt1.json) are preserved.
- Root cause: unconfirmed. Input focus interruption is suspected; initial probe did not record focus, so it cannot establish that cause.
- Action: added focus-state diagnostics to the probe and reran; **no game-code change** was made for this failure. Rerun passed all 7 stages with active focus recorded at each stage endpoint.
- Regression evidence: unit/integration checks cover combined horizontal+jump input and fresh press after landing. Physical-key review remains open. If failure recurs while focused, use the recorded input state to investigate further.

## Evidence and scope

![Milestone 4 jump](../screenshots/milestone-4-jump.png)

This is the native rendered surface captured during the successful fresh-jump+D stage, not a desktop screenshot. Raised platforms, side/underside collision and a general CollisionManager are not implemented. The temporary floor only supports this milestone's landing and resting checks.

Milestone 3 is confirmed. Stop for owner confirmation before Milestone 5.
