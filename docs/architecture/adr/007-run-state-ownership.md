# ADR-007 — Incremental run-state ownership

Date: 2026-11-27. Status: implemented for Milestone 9; accepted through owner milestone confirmation.

Context: ADR-005 specifies explicit states and replacement of a run on restart. The target UML includes GameSession; current tested motion, damage and collection coordination lives in Game and Level.

Decision: add GameState and let Game own PLAYING/GAME_OVER plus `_start_run` and `restart`. Level continues owning entities and score. Preserve the approved update order and replace all mutable Level state when restarting. Keep Pygame-specific input/rendering outside models. WON is reserved for Milestone 10 and is not implemented here.

Alternative: extract GameSession now. This would move working coordination across files during the game-over milestone without adding required behavior. Extraction remains possible when state/level complexity warrants it.

Consequences: fewer moving pieces for the live educational demonstration, straightforward reset tests and no duplicate score/state owners. Game remains the simulation coordinator as well as the frame-loop owner, so target diagrams must clearly distinguish implemented responsibilities from future extraction. This is an implementation refinement of ADR-005, not a change to game rules.

Milestone 10 follow-up: Milestone 9 confirmed; WON and restart from victory now use the same Game-owned terminal guard and reset path. Milestone 10 review pending.
