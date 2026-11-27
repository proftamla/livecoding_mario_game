# Current architecture overview

All 12 milestones confirmed on 2026-11-27. This page describes the delivered implementation; individual milestone documents retain its development history.

The application has four boundaries: keyboard input becomes plain InputFrame data; deterministic rules update Level-owned entities; read-only snapshots are drawn by the renderer; Game manages the window, timing and explicit PLAYING/GAME_OVER/WON states.

Game advances fixed 1/120-second updates with a 0.1-second per-frame cap and draws toward 60 FPS. Level constructs fresh players/enemies from immutable definitions and owns remaining coins, score, projectiles and cooldown. Restart replaces the complete Level and clears input/timing. GameState lives in Game; the original proposed GameSession wrapper was not extracted (ADR-007).

Physics resolves swept X movement, then gravity/Y movement. Enemy patrol uses safe authored paths. Damage handles falls and contact. ProjectileSystem performs nearest-hit horizontal sweeps and removes hit enemies. Renderer, GameArt and HUD draw original local artwork without changing gameplay state. Animations use simulation time and freeze with terminal states.

- [Responsibilities and update contract](architecture.md)
- [UML views](../uml/README.md)
- [Architecture decisions](adr/README.md)
- [Requirements/test mapping](../testing/verification-plan.md)
- [Final QA](../testing/final-qa.md)
