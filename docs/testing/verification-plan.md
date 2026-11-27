# Verification strategy and final traceability

All 12 milestones confirmed. This matrix describes the delivered code and the automated evidence; historical planned cases remain in Git history. [Final QA](final-qa.md) records clean setup, native/reliability/performance results and remaining manual limits.

## Strategy

- Unit: deterministic models/rules, fixed timesteps and explicit fixtures.
- Integration: input, physics, triggers, reset composition and terminal precedence.
- System: real Game lifecycle/rendering, native route and independently installed checkout.
- Regression: all earlier cases plus reproductions of fixed defects.
- Manual: physical keys/window controls, new-player usability and VS Code breakpoint stepping, reported separately from scripted input.

## Functional evidence

| Requirement | Automated evidence | Result | Manual limit |
|---|---|---|---|
| FR-001 initialization | test_window, test_game_loop; fresh checkout | Pass | Native/clean setup detailed in final report |
| FR-002 movement | test_input, test_player, test_collision | Pass | Physical keyboard not independently certified |
| FR-003 jump | test_jumping, test_input | Pass | Native jump pose/landing captured |
| FR-004 gravity | test_jumping, test_collision | Pass | Fixed-step rules verified |
| FR-005 platforms | test_collision (landing, sides, head, thin surfaces, edges) | Pass | Visual geometry reviewed |
| FR-006 coins | test_coins, test_health trigger ordering | Pass | Native collection evidenced |
| FR-007 score/reset | test_coins, test_game_over, test_goal | Pass | HUD reviewed |
| FR-008 patrol | test_enemies | Pass | Native reversals evidenced |
| FR-009 collision/priority | test_collision, test_health, test_goal, test_projectiles | Pass | Swept solid/shot and strict trigger contracts documented |
| FR-010 health/fall | test_health | Pass | Native health/fall recovery evidenced |
| FR-011 game over | test_game_over, test_release | Pass | Freeze and outcome card native checks |
| FR-012 restart | test_game_over, test_goal, test_projectiles, test_release | Pass | Ten-cycle automated case plus native soak |
| FR-013 victory | test_goal | Pass | Exit reached with coins remaining |
| FR-014 interface | test_presentation; native screenshots | Pass automated/visual | New-player usability remains manual |
| FR-015 exit | test_window, test_input, test_release (QUIT/Escape in each state) | Pass | Physical window-button interaction remains manual |
| FR-016 optional shots | test_projectiles | Pass | Explicitly authorized Milestone 11 extension |

## Non-functional evidence

| Requirement | Evidence/status |
|---|---|
| NFR-001 performance | 60-second native average and fixed-step/render-rate regression checks; see final report |
| NFR-002 usability | Compact visible controls, health, score and outcome cards; owner confirmed Milestone 12; separate new-player study not performed |
| NFR-003 maintainability | Modular source, constants, current UML and ADRs; history retains each milestone |
| NFR-004 reliability | 15-minute native automated soak plus at least ten restarts; see final report for completed result and failed attempts |
| NFR-005 modularity | Plain models/rules, immutable input/views, renderer mutation check, dummy-display tests |
| NFR-006 compatibility | Verified macOS ARM64/Python 3.13.5/Pygame Community Edition 2.5.8 only |
| NFR-007 testability | 187-case suite and requirement mapping above |
| NFR-008 documentation | Fresh archived tracked checkout, new venv and pinned dependency install/test/native checks; handbook lockfile reproducibility |

A passing automated matrix is not a claim that unperformed manual checks passed. Native scripts state whether they post SDL events or use a deterministic InputFrame controller. The final soak intentionally controls inputs independently of desktop focus; focused keyboard translation has its own tests. No arbitrary code-coverage percentage substitutes for behavioral evidence.

## Bug records

Milestone result reports retain bug IDs, reproduction, expected/actual behavior, causes, fixes and regression cases. Final QA records dependency remediation and native diagnostic failures. No secrets or credentials are stored as test evidence.
