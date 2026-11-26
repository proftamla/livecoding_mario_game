# Milestone 5 verification results

Date: 2026-11-26. Environment: macOS 26.5 / ARM64, project Python 3.13.5, Pygame 2.6.1, SDL 2.28.4, pytest 8.3.5. No new dependencies or cross-platform claims.

## Automated results

Command: `.venv/bin/python -m pytest -q`. Result: **74 passed** (50 prior regression cases and 24 new collision/level cases).

| Test ID | Requirement | Description | Preconditions | Steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| M5-001 | FR-005/009 | Fast downward landing | Player above raised solid, vy=900 | Advance 0.5s against default solids | Land on platform before ground without penetration | Y=270, vy=0, grounded | Pass |
| M5-002 | FR-003/005 | Stable support and next jump | Player on platform top | Run 240 updates, then jump | No jitter/sinking; jump allowed | Stable Y=270 and fresh jump accepted | Pass |
| M5-003 | FR-005/009 | Swept face crossing both directions | 1px-thick wall/platform fixture | Cross on ±X and ±Y with large displacement | Stop at face rather than tunnel through | All 4 directions resolved | Pass |
| M5-004 | FR-009 | Nearest face and ordering | Two surfaces in both iteration orders | Move down and up across both | Nearest top/underside wins regardless of order | All 4 cases pass | Pass |
| M5-005 | FR-002/005 | Tangency while walking | Player standing on platform top | Resolve X along its top | Top contact does not block horizontal walking | X advances normally | Pass |
| M5-006 | FR-004/009 | Orthogonal separation | Falling player outside platform X range | Cross its Y range | No false collision | Falling position advances | Pass |
| M5-007 | FR-002/003/005 | Authored surface reachability | Game at default spawn | Move to X=620; jump right for 72 fixed steps | Reach platform through normal updates with no penetration | Player lands on platform at Y=270 | Pass |
| M5-008 | FR-009 | Wall/floor corner | Player approaches corner with long step | Resolve horizontal+vertical motion | Both axes stop without penetration | X=160, Y=144, velocities zero | Pass |
| M5-009 | FR-005/009, NFR-004 | Fractional contact stability | Floor top Y=0.2; player at exact mathematical rest | Run ten steps then walk horizontally | Preserve support despite roundoff; no false side block | Stable rest and walking after tolerance fix | Pass |
| M5-010 | NFR-003/004 | Independent level instances | One immutable blueprint | Build two levels; mutate one player | Players independent; immutable geometry may be shared | Expected ownership | Pass |
| M5-011 | FR-003/004 | Unsupported spawn | Spawn above surfaces | Build level and request jump | Initially airborne; no air jump | Correct state and rejection | Pass |
| M5-012 | NFR-004 | Invalid spawn | Blueprint spawn intersects platform | Build level | Clear ValueError rather than unresolved penetration | Rejected | Pass |
| Regression | Earlier milestone requirements | Input, jump, timing, exit | Explicit ground/wall fixtures and updated render hooks | Run prior 50 cases | Earlier supported behavior retained | 50 pass | Pass |

Additional direction-specific side-stop, upward-velocity stop and edge-departure cases form part of the 24 collision cases; the native path below also exercises them in a rendered window.

## Native local results

Command: `.venv/bin/python -m tools.check_milestone5_native`.

| Test ID | Requirement | Description | Preconditions | Steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|---|---|
| M5-N01 | FR-002/003/005 | Approach and jump onto platform | Cocoa window, real clock, default spawn | Script D, then Space; release on landing | Reach and stand on right platform | X=725, Y=270; stable rest | Pass |
| M5-N02 | FR-004/005 | Walk off and fall | Same normal run on platform | Script A until support lost, release | Become airborne, fall to ground | Edge at X=637.5, then ground Y=350 | Pass |
| M5-N03 | FR-005/009 | Head and both side contacts | Isolated native test fixtures | Jump from below; push each side | No penetration; blocked component stops | All targeted stages pass | Pass |
| M5-N04 | FR-005/009 | Fall onto raised platform | Native drop fixture | Drop from above | Raised surface catches player before ground | Y=270, grounded | Pass |
| M5-N05 | FR-015 partial | Cleanup | Completed ten-stage run | Post QUIT | Display released | clean_exit=true | Pass |
| M5-M01 | FR-005/009 | Physical-key/window review | Focused running game | Jump onto each platform; walk off; try underside and sides; exit | Behavior matches instructions | Not exercised by physical UI automation | Not run |
| M5-M02 | NFR-008 partial | Debugger stepping | Current VS Code configuration | Breakpoint in resolver, step/continue | Inspect face selection and support | Instructions/configuration provided; stepping not verified | Not run |

All **10 native scripted stages passed**. [Raw observations](milestone-5-native-results.json) include focus state and identify fixture stages. These are posted SDL events, not physical keystrokes. Fixtures exist only in the check script. No new FPS benchmark is claimed.

## Bug record: BUG-M5-001 — Decimal surface loses support

- Severity: Medium. Status: fixed with regression coverage.
- Description: exact mathematical contact on a fractional-height solid could be treated as an existing penetration.
- Reproduction: floor AABB(0, 0.2, 500, 20); Player at X=100, Y=0.2−56; advance one 1/120s physics step.
- Expected: Y remains -55.8, vy=0, grounded=true.
- Actual before fix: Y=-55.675, vy=15, grounded=false.
- Root cause: floating addition gave player.bottom slightly greater than 0.2; the exact crossed-face comparison rejected that resting contact.
- Fix: 1e-9-pixel contact tolerance in solid face/orthogonal comparisons and overlap geometry, preserving ordinary edge tangency semantics.
- Regression: test_fractional_floor_contact_remains_stable_despite_roundoff checks repeated support and horizontal motion. It failed before the fix; the complete 74-case suite passes after it.

## Screen evidence and limits

![Milestone 5 platforms](../screenshots/milestone-5-platforms.png)

Captured native display surface during stable platform rest, not a desktop screenshot. Static axis-aligned solids are supported; initial penetration is rejected rather than automatically repaired. Moving/sloped/one-way platforms, pits, triggers, enemies and coins are outside this milestone.

Milestone 4 confirmed. Await Milestone 5 confirmation before Milestone 6.
