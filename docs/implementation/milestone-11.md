# Milestone 11 — Projectile mechanics

Date: 2026-11-27. Milestone 10 confirmed; optional Milestone 11 explicitly authorized by the owner. Implemented and tested; owner review pending. Stop before Milestone 12.

## FR-016 extension and design

US-012: fire projectiles to interact with enemies. F is a fresh-press action, not automatic fire. One shot travels in the player's last horizontal direction (initially right); opposite/neutral movement preserves facing. Cooldown 0.25 simulation seconds; a press during cooldown is consumed. Unlimited ammunition, speed 600 pixels/second, size 12×8, lifetime 1.5 seconds. No gravity for shots.

The projectile appears just beyond the player's facing edge at mid-body height. The first swept horizontal collision with a solid or enemy consumes it; solids win exact-distance ties. One hit removes one enemy. No extra score, coin/goal interaction or player self-damage. Enemy defeat is part of this optional extension, not a change to the original MVP baseline. A shot can remove an enemy before same-step contact damage. Rendering reads projectile geometry without mutation.

Game owns input buffering. Level owns mutable projectile state and cooldown; ProjectileSystem owns spawning, cooldown and ordered swept hits. Restart constructs fresh Level, enemies and zero cooldown/empty shots. Falls clear active shots and fire requests, skipping shot triggers for that step; cooldown continues in simulation time. GAME_OVER/WON freeze shots and cooldown with all other gameplay. No shots can be spawned in terminal states.

## Acceptance criteria

- Fresh F creates at most one shot when ready, in the last movement direction; holding/repeats do not autofire.
- F edges survive frames with no fixed update, are consumed once, and clear on focus loss, fall, restart and terminal state.
- Cooldown prevents rapid shots; lifetime/bounds remove unused shots.
- Swept hits stop at the nearest solid/enemy even at high speed; no shooting through walls. One shot cannot remove multiple enemies.
- Defeated enemies no longer patrol or damage; score still comes only from coins.
- Restart restores enemies, score, health, coins, facing, cooldown and shots.
- Preserve victory/game-over behavior; automated and native checks pass before owner review.

## Planned modules

`entities/projectile.py`: mutable motion/lifetime with immutable AABB snapshots. `systems/projectiles.py`: fire/cooldown/sweep rules independent of Pygame. `entities/player.py`: facing direction. `levels/level.py`: shot ownership. `systems/input_frame.py` and `input_manager.py`: F edge. `game/game.py`: ordered update/buffering. `ui/renderer.py`: draw shots and controls. Tests isolate rules; native check exercises the real loop. No new dependency.

## Run and live demonstration

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
.venv/bin/python -m tools.check_milestone11_native
```

VS Code: **Platform Adventure — Milestone 11**, F5. Click the game window and press F once from spawn to shoot the default enemy. Hold F to verify no automatic fire. Turn left, release movement, then press F again to fire left. Jump and shoot to test raised shots against solid platforms. Reach the green flag, press R and confirm the enemy returns and shooting state clears.

Teach Player.facing, InputFrame.fire_pressed, Game.pending_fire, ProjectileSystem.try_fire and hit_fraction/step, then the renderer. A breakpoint at first-hit selection shows distance ordering and solid priority. Interactive debugging remains a manual review check.

Implementation uses immutable AABB snapshots for drawing, mutable Projectile instances for motion/lifetime, and Level tuples for ownership. Horizontal sweeps compare against current post-patrol enemy positions; this is not a general continuous two-body physics engine. The authored enemy speed is 90 pixels/second and moves 0.75 pixels per fixed update. No rendering code changes game state and no extra dependencies were added.

[Verification results](../testing/milestone-11-results.md). Await confirmation before Milestone 12: UI improvements and game polish.

## Owner review

Milestone 11 confirmed on 2026-11-27; Milestone 12 authorized. Previous status above is historical.
