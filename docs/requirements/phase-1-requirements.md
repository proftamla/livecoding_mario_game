# Phase 1 — Requirements Engineering

Status: APPROVED by project owner on 2026-11-26.
No code has been written. Approval accepts the documented MVP defaults. Environment-specific details remain to be verified before implementation.

## 1. Project vision

Develop a small, playable 2D platform adventure using Python and Pygame while demonstrating a systematic software engineering process from requirements to a tested, documented GitHub repository. Keep the project understandable for teaching and live demonstration.

## 2. Problem statement

Provide a practical example connecting software engineering concepts to a working application. Players need responsive controls, understandable objectives and clear feedback. Developers and learners need traceable requirements, modular design, incremental implementation, repeatable tests and reproducible setup.

## 3. Stakeholders

| Stakeholder | Needs |
|---|---|
| Player | Responsive controls and clear feedback. |
| Project owner | Validate scope, review deliverables and approve progression. |
| Developer | Implement and maintain understandable modular software. |
| Learner / technical audience | Understand SDLC practices and technical decisions. |
| QA tester | Verify requirements, record defects and check fixes. |
| GitHub visitor / website user | Read documentation, download and run the project. Browser gameplay is outside the proposed MVP. |

One person may hold several roles.

## 4. User stories

| ID | Story |
|---|---|
| US-001 | As a player, I want the game to open in a playable state, so that I can start playing easily. |
| US-002 | As a player, I want to move left and right, so that I can explore the level. |
| US-003 | As a player, I want to jump and land on platforms, so that I can overcome obstacles. |
| US-004 | As a player, I want to collect coins and see my score, so that I can track my progress. |
| US-005 | As a player, I want moving enemies, so that the level presents a challenge. |
| US-006 | As a player, I want visible health and predictable damage rules, so that I understand collision consequences. |
| US-007 | As a player, I want a clear game-over state and restart option, so that I can try again. |
| US-008 | As a player, I want an identifiable exit and winning state, so that I know how to complete the level. |
| US-009 | As a player, I want visible controls and status information, so that I can understand the game without assistance. |
| US-010 | As a developer or learner, I want documented setup, architecture and tests, so that I can run, understand and extend the project. |
| US-011 | As a player, I want to close the game normally, so that I can finish without forcing termination. |
| US-012 | As a player, I may want to fire projectiles, so that I have another way to interact with enemies. |

## 5. Functional requirements

Must = required for MVP; Could = optional. Numerical gameplay defaults below were accepted with Phase 1 approval.

| ID | Description | Priority | Story | Acceptance criteria |
|---|---|---|---|---|
| FR-001 | Game initialization | Must | US-001 | Documented launch command opens the window and initializes level, player, score and health without an unhandled error. |
| FR-002 | Player movement | Must | US-002 | Left/Right or A/D moves in the corresponding direction; releasing movement keys stops horizontal movement. Solid boundaries prevent escape. |
| FR-003 | Jumping | Must | US-003 | Space initiates a grounded jump; airborne presses do not initiate an additional jump. |
| FR-004 | Gravity | Must | US-003 | An unsupported player accelerates downward and stops falling on solid ground or a platform. |
| FR-005 | Platform interaction | Must | US-003 | Player lands and stands without sinking or visible jitter. Solid sides and undersides block passage. |
| FR-006 | Coin collection | Must | US-004 | Touching a coin removes it; each coin is collected once per playthrough. |
| FR-007 | Score management | Must | US-004 | Each coin adds 10 points (approved default); displayed score updates and resets to zero on restart. |
| FR-008 | Enemy movement | Must | US-005 | At least one enemy patrols between defined limits and reverses at those limits. |
| FR-009 | Collision detection | Must | US-003–008 | Collisions consistently trigger solid-surface, coin, enemy, fall and exit behavior. |
| FR-010 | Player lives and health | Must | US-006 | Start with 3 health points (approved default). Contact removes one point followed by 1 second immunity (approved default). Falling removes one point and respawns player if health remains. |
| FR-011 | Game-over state | Must | US-007 | Zero health displays game over and stops active gameplay updates. Health never becomes negative. |
| FR-012 | Restart functionality | Must | US-007 | R from game over or victory resets player position, health, score, coins and enemies. |
| FR-013 | Goal and winning state | Must | US-008 | Reaching exit alive displays victory and stops active gameplay. All coins are not required (approved default). |
| FR-014 | Gameplay interface | Must | US-009 | Show score, health, controls and applicable game-over/victory message without obscuring essential gameplay. |
| FR-015 | Application exit | Must | US-011 | Window close or Escape exits cleanly during gameplay and terminal states. |
| FR-016 | Projectile mechanics (optional extension) | Could | US-012 | Milestone 11 authorized: fresh F fires in last movement direction, 0.25s cooldown, first solid/enemy hit consumes shot; enemy removed without bonus score. See detailed behavior and acceptance in Milestone 11 notes. |

## 6. Non-functional requirements

| ID | Category | Approved requirement |
|---|---|---|
| NFR-001 | Performance | Target 60 FPS; average at least 55 FPS in a representative 60-second session on agreed reference hardware. Movement and physics use elapsed time. |
| NFR-002 | Usability | Controls are visible before/during play; a new player can identify movement, jump, restart and exit controls from the interface. |
| NFR-003 | Maintainability | Clear module responsibilities, documented non-obvious decisions and no unexplained repeated gameplay constants. |
| NFR-004 | Reliability | Representative 15-minute session and 10 consecutive restarts without unhandled exceptions or stale state. |
| NFR-005 | Modularity | Defined input, gameplay, rendering, level-data and state boundaries. Important logic testable without a visible window. |
| NFR-006 | Compatibility | Runs on agreed target OS and documented Python/Pygame versions. Additional OS support claimed only after verification. |
| NFR-007 | Testability | Every Must requirement maps to a test case; deterministic gameplay rules have automated tests where practical. |
| NFR-008 | Documentation | Repository instructions alone support virtual-environment creation, dependency installation, running and testing. |

## 7. Constraints, assumptions and dependencies

- Required: Python, Pygame, VS Code, Git and GitHub.
- Proposed target: local desktop application; no localhost web server required.
- Explicit review and approval before each next phase; confirmation before each next implementation increment.
- Proposed MVP: single-player, keyboard controls, one completable level, simple shapes and placeholder graphics.
- Proposed rules: solid platforms, health rather than separate lives, enemy contact causes damage; enemy defeat outside MVP.
- Runtime dependency: Pygame and required transitive dependencies; no online service required to play.
- Development dependencies: pytest and appropriate testing utilities, Git.
- GitHub destination: https://github.com/proftamla/livecoding_mario_game (provided by owner).
- Exact Python/Pygame versions, window dimensions and reference hardware remain to be recorded before implementation.

## 8. Risk analysis

| Risk | Likelihood / impact | Mitigation |
|---|---|---|
| Scope expansion | Medium / High | Freeze MVP; review additions separately. |
| Physics/collision defects | Medium / High | Incremental tests of landing, edges, head impacts and falls. |
| Stale restart state | Medium / Medium | Full reset checks and repeated restarts. |
| Environment differences | Medium / High | Document versions; verify fresh virtual environment. |
| Difficult GUI automation | High / Medium | Independent logic tests plus repeatable manual checks. |
| Impossible level | Medium / High | Verify complete spawn-to-exit route. |
| Documentation drift | Medium / Medium | Update requirements, tests and instructions with changes. |
| Unlicensed assets | Low / Medium | Begin with shapes; document later asset provenance/licenses. |

## 9. MVP definition

One level with ground, platforms, coins, a patrolling enemy and exit; movement, jumping, gravity, collisions; score, health, damage and fall recovery; game over, victory, restart and clean exit; simple graphical interface; automated logic tests, documented manual checks and reproducible setup.

Outside proposed MVP: projectiles, multiple levels, saving, multiplayer, advanced animations and sound.

## 10. MVP completion criteria

1. FR-001 through FR-015 pass mapped acceptance tests.
2. Approved non-functional requirements verified.
3. Player completes level from a fresh start.
4. Game over, victory and restart work consistently.
5. Automated tests pass; manual results recorded.
6. No unresolved defect prevents launch, normal play, completion, restart or exit.
7. Setup and execution succeed in a fresh virtual environment.
8. Documentation includes requirements, architecture, UML, installation, controls, tests, known issues and screenshots.
9. Meaningful Git history and publication checks completed.

## 11. Validation and approval

Owner approval: “I approve Phase 1. Please proceed with Phase 2: architecture, Mermaid UML diagrams, and design decisions, and save the documentation in the project folder.”

Approval covers the documented MVP: desktop execution, one level, 3 health points, 1-second damage immunity, 10 points per coin, and coins optional for victory. Historical “proposed” wording above records the original draft; these defaults now form the requirements baseline.

Environment details still require verification before implementation: target OS support, performance reference hardware, window dimensions, and Python/Pygame versions. The local machine is macOS; no additional OS support is claimed.

Phase 2 was subsequently approved on 2026-11-26. Milestones 1–4 confirmed. Milestone 5 authorized and awaits confirmation before Milestone 6.

## 12. Test and defect records

Test fields: Test ID, Requirement ID, description, preconditions, steps, expected result, actual result, status. Actual results remain Not run until executed.

Bug fields: Bug ID, description, severity, reproduction steps, expected behavior, actual behavior, root cause, fix, regression test.

## Implementation progress — Milestone 3

Milestones 1 and 2 confirmed. FR-002 is implemented for horizontal movement, aliases, release, opposite directions and window boundaries, with automated/scripted native evidence in the Milestone 3 report. Physical-key review remains explicit. FR-001/014/015 remain partial for the full-game acceptance scope. No FR-003/004 jumping or gravity implementation yet. Await Milestone 3 confirmation before Milestone 4.

## Implementation progress — Milestone 4

FR-003 and FR-004 now have automated and scripted native jump/gravity/landing evidence with a temporary scalar floor. Physical-key review remains explicit. FR-005 raised-platform interaction and FR-009 general solid collision remain future work. Confirm Milestone 4 before starting Milestone 5.

## Implementation progress — Milestone 5

FR-005 now has solid-platform landing, support, side/underside and edge-departure evidence. FR-009 solid collision detection is implemented; coin/enemy/goal trigger behavior remains future acceptance work. Milestone 5 uses static rectangles, a safe full-width ground slab and two raised platforms. Physical-key review remains explicit. Confirm Milestone 5 before coins/score in Milestone 6.

## Milestone 6 progress — 2026-11-27

Owner confirmed Milestone 5. FR-006 coin collection, FR-007 ten-point scoring and the coin/score portions of FR-009/014 now have automated and native evidence. Restart acceptance remains Milestone 9. See [Milestone 6 results](../testing/milestone-6-results.md). Stop before Milestone 7 pending owner confirmation.

## Milestone 7 progress — 2026-11-27

Milestone 6 confirmed. FR-008 patrol implemented with automated/native evidence. Enemy damage/health remain Milestone 8. See [results](../testing/milestone-7-results.md). Await owner confirmation before Milestone 8; earlier status entries are historical.

## Milestone 8 progress — 2026-11-27

Milestone 7 confirmed. FR-010 health/immunity/nonlethal fall recovery and health display implemented with automated/native evidence. Game-over/restart remain Milestone 9. See [results](../testing/milestone-8-results.md). Await owner confirmation before Milestone 9. Earlier gate entries are historical.

## Milestone 9 progress — 2026-11-27

Milestone 8 confirmed. FR-011 game over and FR-012 restart from game over implemented; FR-007 score reset and FR-014 terminal display have evidence. Victory/restart from victory remain Milestone 10. See [results](../testing/milestone-9-results.md). Await confirmation before Milestone 10. Earlier gate entries are historical.

## Milestone 10 progress — 2026-11-27

Milestone 9 confirmed. FR-013 goal/victory and the remaining goal/terminal/restart portions of FR-009/012/014 implemented with automated/native evidence. Coins remain optional for victory. See [results](../testing/milestone-10-results.md). Await confirmation before Milestone 11 (optional projectiles). Earlier gate entries are historical; full MVP/project acceptance is not implied by milestone tests alone.

## Milestone 11 progress — 2026-11-27

Milestone 10 confirmed; owner explicitly requested optional projectiles. FR-016 behavior/acceptance and design recorded before coding in [Milestone 11](../implementation/milestone-11.md). This extension adds shooting and enemy defeat outside the original MVP baseline. Await owner confirmation before Milestone 12. Earlier exclusions/statuses record the original baseline or earlier milestones.

## Milestone 12 progress — 2026-11-27

Milestone 11 confirmed; owner requested UI/game polish and real character/scenery artwork. Original generated art, animated explorer/beetle and a compact health/score HUD are implemented and tested. FR-014 presentation improved; gameplay rules unchanged. See [results](../testing/milestone-12-results.md). Stop for owner review. Full project acceptance and publication have not been declared; earlier gate entries are historical.

## Final publication authorization — 2026-11-27

Owner confirmed Milestone 12 and requested final QA, updated documentation and pushing the completed game/assets to proftamla/livecoding_mario_game. All 12 milestone gates are confirmed. The final QA report records execution evidence and manual/compatibility limits. Earlier gate/status entries are historical.

Final runtime refinement: final QA selects the Pygame-compatible pygame-ce 2.5.8 wheel on the verified Mac after a legacy-runtime native blit crash. Gameplay requirements remain unchanged; see ADR-009 and final QA.
