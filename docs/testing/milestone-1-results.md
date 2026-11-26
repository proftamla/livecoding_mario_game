# Milestone 1 verification results

Date: 2026-11-26. Environment: macOS 26.5, Apple ARM64; Python 3.13.5 in project `.venv`; Pygame 2.6.1; SDL 2.28.4; pytest 8.3.5. Other operating systems are not yet verified. This is an environment record, not an FPS reference-hardware benchmark.

## Automated checks

Command: `.venv/bin/python -m pytest -q` from the repository root.
Actual result: **4 passed**. Dependency check: `.venv/bin/python -m pip check` → **No broken requirements found**.

| Test ID | Requirement | Description | Preconditions | Steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| M1-001 | FR-001 partial, FR-015 partial | Create window and close event | Virtual environment; SDL dummy driver; Renderer | Run Game; capture surface size/title; post unrelated key then QUIT | 960×540 surface, correct title, returns and releases display/fonts | Expected size/title; both modules uninitialized after return | Pass |
| M1-002 | FR-015 partial | Escape exits | Same as M1-001 | Run Game; post unrelated key then Escape KEYDOWN | Returns and releases display/fonts | Both modules uninitialized after return | Pass |
| M1-003 | NFR-004 partial | Cleanup on drawing failure | Dummy driver; renderer mocked to raise RuntimeError | Start Game and trigger render failure | Error propagates; display/fonts released | Expected RuntimeError; resources released | Pass |
| M1-004 | NFR-005 partial | Import without window side effects | Display uninitialized | Import src.main without calling main | No display initialization | Display remains uninitialized | Pass |

These use the real Pygame lifecycle and queue with a virtual display. They are integration checks, not a substitute for native UI verification. They do not establish acceptance for future gameplay or terminal-state exit behavior.

## Local native and VS Code checks

| Test ID | Requirement | Description | Preconditions | Steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| M1-005 | FR-001 partial | Native display smoke check | Local desktop, `.venv`, no dummy video driver | Initialize Game; draw screen; capture rendered surface; post close event | Native Cocoa driver, 960×540 rendering, clean return | Cocoa backend and size confirmed; screen inspected; display uninitialized on exit | Pass |
| M1-006 | NFR-008 partial | VS Code debug launch | Python and debugpy extensions installed, launch configuration | Open project/main.py and press F5 | Debug session starts with project environment | Active Platform Adventure — Milestone 1 session observed; status bar showed `.venv (3.13.5)` | Pass |
| M1-007 | FR-015 partial | Physical Escape/window-close interaction | Native window running | Focus window, press Escape; relaunch and click close | Each action exits cleanly | Not completed: native UI automation could not reliably target the Anaconda Python window | Not run |
| M1-008 | NFR-008 partial | Breakpoint/step interaction | Configured VS Code debugger | Set breakpoint, F5, step and continue | Stops at breakpoint and resumes | Instructions provided; interactive stepping not verified | Not run |

## Rendered screen evidence

![Milestone 1 rendered surface](../screenshots/milestone-1-window.png)

This image is the native display surface captured during the smoke check, not a desktop screenshot. No player, level or animation is present.

## Limitations and review

The event-handling logic is verified for queued QUIT and Escape, including on the dummy display; the native smoke check verifies Cocoa drawing and queued close. Physical UI actions and interactive debugger stepping remain for review. Full FR-001, FR-014, FR-015 across future game states, FPS targets and other gameplay acceptance tests remain open.

No source defect was found in these checks. Window-selection failures are a verification-tool limitation rather than a confirmed game defect. Stop for owner confirmation before Milestone 2.
