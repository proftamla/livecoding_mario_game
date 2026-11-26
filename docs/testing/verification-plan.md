# Verification design and requirements traceability

Status: Planned, NOT RUN. Phase 2 defines checks; executable tests begin with their implementation milestones.

## Strategy

- Unit: plain gameplay logic, fixed elapsed time, explicit inputs, no rendering. pytest; mock adapters only when isolation requires it.
- Integration: physics/solids, session/entity interactions, input translation and restart composition.
- System: complete game lifecycle and a reachable exit using documented launch/setup.
- Regression: rerun relevant checks after changes and retain a reproducing check for each fixed defect.
- Manual: visual feedback, controls, smoothness, window close, real VS Code debugging and full playthrough.

Prefer fixtures with small explicit levels. Avoid tests that merely duplicate implementation. No arbitrary coverage percentage substitutes for behavior verification.

## Functional traceability and planned cases

| Test | Requirement | Components | Planned steps and expected result | Type | Status |
|---|---|---|---|---|---|
| TC-001 | FR-001 | Main, Game, Level | Launch fresh environment; window and initialized run appear without exception | System/manual | Not run |
| TC-002 | FR-002 | InputManager, Player, Physics | Hold each direction, both, then release; correct direction, cancel and stop; walls block escape | Unit/integration/manual | Not run |
| TC-003 | FR-003 | Player, InputManager | Jump grounded, repeat airborne and hold Space; one jump, no additional airborne/automatic landing jump | Unit/integration | Not run |
| TC-004 | FR-004 | Physics | Advance unsupported player by fixed steps; downward speed increases until configured cap; landing stops descent | Unit | Not run |
| TC-005 | FR-005 | Collision, Physics | Land, walk off, hit side/underside and cross a thin surface in a step; correct blocking and grounded state | Unit/integration/manual | Not run |
| TC-006 | FR-006 | Coin, Session | Overlap coin on repeated steps; one collection and no further availability | Unit/integration | Not run |
| TC-007 | FR-007 | Session, UI | Collect two coins then restart; scores 10, 20, then 0 with matching HUD | Unit/integration/manual | Not run |
| TC-008 | FR-008 | Enemy | Advance through each patrol endpoint; clamp, reverse and remain in bounds | Unit | Not run |
| TC-009 | FR-009 | Collision, Session | Check edge contacts, overlaps, multiple solids and enemy/goal overlap together; documented trigger and priority rules hold | Unit/integration | Not run |
| TC-010 | FR-010 | Player, Session | Start at 3 health; contact multiple enemies, contact during immunity, advance 1 second, contact again; one loss per eligible step | Unit/integration | Not run |
| TC-010B | FR-010 | Session, Level | Fall while immune; lose one health, respawn safely with zero velocity if alive; score/coins persist | Integration | Not run |
| TC-011 | FR-011 | Session, UI | Take lethal damage; health 0, GAME_OVER, updates frozen and overlay visible | Unit/integration/manual | Not run |
| TC-012 | FR-012 | Game, Definition, Input | From each terminal state press R; fresh entities, health 3, score 0, timers/input/time reset; repeat 10 times | Integration/system | Not run |
| TC-013 | FR-013 | Goal, Session, UI | Reach exit alive without all coins; WON and frozen gameplay; lethal contact plus exit produces GAME_OVER | Integration/manual | Not run |
| TC-014 | FR-014 | Renderer, UI | Inspect play and both terminal states; controls, health, score and messages readable without blocking essential play | Manual | Not run |
| TC-015 | FR-015 | InputManager, Game | Escape and window-close in each state; process exits and resources released | System/manual | Not run |

FR-016 remains outside MVP. A later approved projectile design must define tests before implementation.

## Non-functional verification

| Requirement | Verification |
|---|---|
| NFR-001 | Record reference hardware, OS, versions and representative route; measure 60 seconds, average >=55 FPS against 60 FPS target. Test movement consistency with different render schedules. |
| NFR-002 | New player identifies movement, jump, restart and exit using interface instructions. |
| NFR-003 | Review naming, responsibilities, comments, constants and ADR alignment. |
| NFR-004 | 15-minute play session and 10 consecutive restarts; no exception or stale state. |
| NFR-005 | Model import/test without visible display; review dependency direction. |
| NFR-006 | Fresh setup on declared target OS/version combination; claim additional compatibility only if tested. |
| NFR-007 | Maintain requirement-to-case mapping and run automated deterministic logic checks. |
| NFR-008 | Follow README alone in a fresh virtual environment to install, launch and test. |

## Detailed execution record template

Use this template for each case when the feature is ready. The matrix above is planning, not an execution report.

| Field | Value |
|---|---|
| Test ID | TC-... |
| Requirement ID | FR-... / NFR-... |
| Test description | Specific behavior under verification |
| Preconditions | Environment, initial state and fixture |
| Test steps | Numbered reproducible actions with timing where relevant |
| Expected result | Observable, measurable outcome |
| Actual result | Not run |
| Status | Not run / Pass / Fail / Blocked |

Record commit, environment and evidence alongside each executed case.

## Defect template

Bug ID; description; severity; reproduction steps; expected behavior; actual behavior; root cause (unknown until investigated); fix; regression test; resolution status. Diagnose systematically; preserve a failing reproduction before applying a fix when practical.
