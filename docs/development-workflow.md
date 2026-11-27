# Development workflow

## Technology and teaching approach

Python, Pygame, VS Code, Git and GitHub. Explain decisions as architect, requirements engineer, developer, QA engineer and mentor. Preserve modularity and understandable code suitable for live educational demonstration. Debug systematically rather than rewriting everything.

## Phase gates

1. Requirements: vision, problem statement, stakeholders, stories, FRs, NFRs, constraints, assumptions, dependencies, risks, MVP and measurable acceptance criteria. No code. Stop for explicit approval.
2. Architecture and design: modular responsibilities, module structure and Mermaid UML for use cases, classes, sequences, activities and components. Mermaid flowcharts may represent unsupported diagram types. Show appropriate relationships, inheritance, composition and aggregation. Cover initialization, movement, jumping, coins, enemy contact, game over and restart in sequence diagrams. Record ADRs for Pygame, modularity, logic/rendering separation, collisions and states. Stop for explicit approval before implementation.
3. Setup and implementation: verify Python, VS Code and Python extension; create virtual environment; install dependencies; document running/debugging. One milestone at a time unless explicitly requested otherwise. Explain objective, requirement IDs, affected modules, design, code, file placement and commands; run or describe relevant tests; verify functionality; wait for confirmation before next increment.
4. QA: testing integrated throughout development. Unit, integration, system, regression and manual testing; pytest and appropriate mocks. Test logic independently of rendering where practical. Record complete test cases and defect lifecycle. Test each feature immediately.
5. Local execution: verify VS Code launch, documented command, virtual environment, minimal dependencies, reproducible setup and debugging before publication.
6. Documentation: maintain README, description, features, requirements, install/development/run/test instructions, architecture, UML, structure, known issues, roadmap and screenshots. A GitHub visitor must be able to run independently.
7. Git/GitHub: use Git progressively from the beginning with meaningful feat/test/docs commits. Before publication verify ignore rules, temporary files, secrets, dependencies, passing tests, complete README, UML and screenshots or demonstration GIF if possible. Final deliverables include source, modular design, UML, requirements, tests, installation instructions, README, Git history and GitHub repository.

Review and explicitly approve each phase before moving to the next. Testing, documentation and Git progress throughout, despite their dedicated review phases.

## Implementation milestones

1. Project setup and game window
2. Game loop
3. Player and keyboard controls
4. Jumping and gravity
5. Platforms and collision detection
6. Coins and score
7. Enemies
8. Lives and health
9. Game over and restart
10. Goal and winning state
11. Optional projectiles
12. UI improvements and polish

## Proposed future structure

README.md, requirements.txt, .gitignore; docs/{requirements,architecture,uml,testing}; src/main.py and src/{game,entities,levels,systems,ui}; tests; assets/{images,sounds,fonts}.

Possible components: Game, GameState, Player, Platform, Coin, Enemy, optional Projectile, CollisionManager, Level, UI, InputManager. These are design candidates, not approved architecture. Explain structural changes. Create source/dependency/debug configuration during approved implementation, not during requirements documentation setup.

## Present authorization

Phases 1 and 2 approved; Milestones 1–4 confirmed. Milestone 5 (platforms and collision detection) authorized on 2026-11-26. Stop for owner confirmation after verification before starting Milestone 6. Prior authorization established the local project and GitHub destination.

## Current gate — 2026-11-27

Milestones 1–5 confirmed. Milestone 6 coins and score implemented and locally tested; await owner confirmation before Milestone 7. Earlier gate entries are historical.

## Milestone 7 progress — 2026-11-27

Milestone 6 confirmed. FR-008 patrol implemented with automated/native evidence. Enemy damage/health remain Milestone 8. See [results](testing/milestone-7-results.md). Await owner confirmation before Milestone 8; earlier status entries are historical.

## Milestone 8 progress — 2026-11-27

Milestone 7 confirmed. FR-010 health/immunity/nonlethal fall recovery and health display implemented with automated/native evidence. Game-over/restart remain Milestone 9. See [results](testing/milestone-8-results.md). Await owner confirmation before Milestone 9. Earlier gate entries are historical.

## Milestone 9 progress — 2026-11-27

Milestone 8 confirmed. FR-011 game over and FR-012 restart from game over implemented; FR-007 score reset and FR-014 terminal display have evidence. Victory/restart from victory remain Milestone 10. See [results](testing/milestone-9-results.md). Await confirmation before Milestone 10. Earlier gate entries are historical.

## Milestone 10 progress — 2026-11-27

Milestone 9 confirmed. FR-013 goal/victory and the remaining goal/terminal/restart portions of FR-009/012/014 implemented with automated/native evidence. Coins remain optional for victory. See [results](testing/milestone-10-results.md). Await confirmation before Milestone 11 (optional projectiles). Earlier gate entries are historical; full MVP/project acceptance is not implied by milestone tests alone.

## Milestone 11 progress — 2026-11-27

Milestone 10 confirmed; owner explicitly requested optional projectiles. FR-016 behavior/acceptance and design recorded before coding in [Milestone 11](implementation/milestone-11.md). This extension adds shooting and enemy defeat outside the original MVP baseline. Await owner confirmation before Milestone 12. Earlier exclusions/statuses record the original baseline or earlier milestones.

## Milestone 12 progress — 2026-11-27

Milestone 11 confirmed; owner requested UI/game polish and real character/scenery artwork. Original generated art, animated explorer/beetle and a compact health/score HUD are implemented and tested. FR-014 presentation improved; gameplay rules unchanged. See [results](testing/milestone-12-results.md). Stop for owner review. Full project acceptance and publication have not been declared; earlier gate entries are historical.

## Final publication authorization — 2026-11-27

Owner confirmed Milestone 12 and requested final QA, updated documentation and pushing the completed game/assets to proftamla/livecoding_mario_game. All 12 milestone gates are confirmed. The final QA report records execution evidence and manual/compatibility limits. Earlier gate/status entries are historical.
