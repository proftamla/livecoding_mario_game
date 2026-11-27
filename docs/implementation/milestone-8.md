# Milestone 8 — Lives and health

Date: 2026-11-27. Owner confirmed Milestone 7. Milestone 8 implemented and locally tested; await confirmation before Milestone 9 (game over and restart).

## Requirements and scope

FR-010 / US-006: start at 3 health; enemy contact removes one point and grants 1 second immunity; falling removes one point even while immune and respawns if health remains. Health never becomes negative. FR-009 enemy/fall triggers and FR-014 health display are implemented. The agreed design uses health rather than a separate lives counter.

FR-011 terminal state and FR-012 restart remain Milestone 9. In this intermediate build zero health stays zero, and a lethal fall does not respawn. Active simulation still runs at zero: no game-over screen, terminal update gate or R restart has been added. Exit and relaunch for a fresh run.

## Steps and affected files

1. `src/game/config.py`: MAX_HEALTH=3, DAMAGE_IMMUNITY_SECONDS=1.0, FALL_Y=540.
2. `src/entities/player.py`: health and immunity fields, deterministic tick_immunity, take_damage, respawn, and read-only PlayerView values.
3. `src/systems/damage.py`: separate fall and enemy overlap rules without Pygame imports. Fall is processed first; at most one health point can be removed per update, including overlapping enemies.
4. `src/levels/level.py`: remember authored spawn and whether it has support; respawn resets position, both velocities and grounding while preserving score, remaining coins and enemy patrol progress.
5. `src/levels/definition.py`: default ground now begins at X=120, exposing a 120-pixel left-edge pit. Spawn/platforms/coins/patrol remain unchanged. Full-width GROUND_AND_WALLS remains available for isolated test fixtures.
6. `src/game/game.py`: tick immunity, update motion, advance enemies, handle fall, then coins and enemy damage. A fall skips other triggers for that step. Coin collection precedes enemy damage as approved.
7. `src/ui/renderer.py`: show numeric health and immunity; gold player color while immune. All presentation reads snapshots and does not change model state. VS Code launch label updated.
8. Add unit/integration/native checks, update docs and UML, reopen the game and stop for review.

## Design choices

Immunity counts simulation seconds, not wall-clock time. A 1e-9-second expiration tolerance prevents floating-point residue from extending a one-second timer by another fixed update. Enemy hits during immunity are ignored. Falls bypass immunity, take exactly one point, and grant fresh immunity on nonlethal respawn. The fall boundary is the player's top reaching the window bottom (Y=540), so the whole player has left the viewport.

DamageSystem follows the approved separation of rules and drawing. GameSession/state extraction remains later state-management work; no new dependency or full-game rewrite was needed. The new pit makes the approved fall rule demonstrable in the default level.

## Commands and live demonstration

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
.venv/bin/python -m tools.check_milestone8_native
```

VS Code: **Platform Adventure — Milestone 8**, F5. Click the game window. Move with A/D or arrows and jump with Space. Touch the red enemy: health becomes 2 and the player turns gold briefly. Walk left into the pit: lose another point and return to spawn with score/coins preserved if health remains. Escape exits; relaunch starts fresh.

Teach Player.take_damage, DamageSystem.handle_fall, Game.update order and the renderer HUD. Breakpoints reveal immunity countdown and trigger priority; interactive debugger stepping remains a manual review item.

[Verification results](../testing/milestone-8-results.md). Await owner confirmation before Milestone 9.

## Owner review

Milestone 8 confirmed on 2026-11-27; Milestone 9 authorized. Zero-health limitations above describe the historical Milestone 8 build and are resolved by Milestone 9.
