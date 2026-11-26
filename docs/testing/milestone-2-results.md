# Milestone 2 verification results

Date: 2026-11-26. Environment: macOS 26.5 / ARM64, Python 3.13.5, Pygame 2.6.1, SDL 2.28.4, pytest 8.3.5. Local virtual environment retained from Milestone 1.

## Automated results

Command: `.venv/bin/python -m pytest -q` from the repository root.
Actual result: **14 passed**. Includes the four Milestone 1 lifecycle checks, adapted to the new nonblocking event polling and Renderer signature.

| Test ID | Requirement | Description | Preconditions | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| M2-001 | NFR-001/007 partial | Updates independent of render frequency | Pure FixedStepTimer; no display | Advance 1 second in 30, 60 and 144 equal frame intervals | 120 equal updates for each schedule | 120 updates, each 1/120 second, for all 3 schedules | Pass |
| M2-002 | NFR-001 partial | Fractional carry | Fresh timer | Submit two half-step durations | First has no update; second has exactly one | Expected counts and duration | Pass |
| M2-003 | NFR-001/004 partial | Long stall protection | Fresh timer | Submit 5 seconds, then zero, then one fixed step | At most 12 updates; no large catch-up backlog; recovery next step | 12 updates totaling 0.1s; 0 then 1 on next calls | Pass |
| M2-004 | NFR-004 partial | Invalid time guard | Fresh timer | Submit negative, NaN and infinite elapsed values | Explicit ValueError | All 3 rejected | Pass |
| M2-005 | NFR-005/007 partial | Independent update and rendering | Game and Renderer created; no window | process_frame for 1/60 second | 2 updates, 1 processed frame, 1/60 simulation second, no display needed | Expected diagnostics | Pass |
| M2-006 | FR-015, NFR-001 partial | Loop ordering and pacing | Dummy display, deterministic clock/event adapter | Render one 25ms frame, then return QUIT on next poll | Target 60 passed to clock; 3 updates then one render; no work after QUIT | Exact ordering and cleanup verified | Pass |
| M1 regression | FR-001/015, NFR-004/005 partial | Previous lifecycle behavior | Dummy display | Run QUIT, Escape, renderer-error and safe-import checks | Correct dimensions/title, exit, error propagation and cleanup | All 4 pass with current API | Pass |

## Native local results

The probe runs the real Game and Renderer using SDL's Cocoa backend. It captures the rendered surface and posts a Pygame exit event after its observation period. No dummy display or fake clock is used. See [raw observations](milestone-2-native-results.json).

| Test ID | Requirement | Description | Preconditions | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| M2-007 | FR-001/015, NFR-001 partial | 60-second native loop smoke check | Local desktop, .venv, Cocoa driver | Run for >=60 seconds; capture surface; post QUIT | Repeated updates/rendering, >=55 average FPS for this diagnostic screen, clean exit | 60.010s, 3562 frames, 7214 updates, 59.34 average FPS, clean exit | Pass |
| M2-008 | FR-015 partial | Native queued Escape | New native window | Run briefly, post Escape KEYDOWN | Loop ends and releases display | 16 rendered frames; clean exit | Pass |
| M2-009 | FR-015 partial | Physical keyboard/window controls | Native app running | Focus window; press Escape or click close | Normal user action exits | Not exercised through UI automation in this milestone | Not run |
| M2-010 | NFR-008 partial | Interactive debugger stepping | Current VS Code launch configuration | Set breakpoint in process_frame, F5, step/continue | Breakpoint stops and resumes | Configuration updated; interactive stepping not verified | Not run |

Average FPS uses wall-clock duration between the first and last observed rendered frames, not the short moving-average FPS shown on screen. Frame pacing is a target, not a promise of exact 60 FPS. Diagnostic simulation seconds come from SDL elapsed milliseconds and fixed-step counts; they are not a precision wall clock, especially after capped stalls.

This lightweight diagnostic screen exceeds 55 FPS in the local smoke run. This does **not** establish performance acceptance for a complete game or a representative gameplay route. Exact machine model/reference hardware and other OS support remain to be documented before full NFR acceptance.

## Evidence

![Milestone 2 loop diagnostics](../screenshots/milestone-2-loop.png)

This is a captured native rendered surface, not a desktop screenshot. The moving marker is a timing indicator, not a player or projectile.

## Defects and gate

No confirmed source defect found in these checks. No requirements for player movement or later features are accepted by this report. Milestone 1 is confirmed. Milestone 2 is ready for owner review; stop before Milestone 3.
