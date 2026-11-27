# Components and implementation contract

Current delivered implementation after owner confirmation of all 12 milestones.

| Module/component | Responsibility |
|---|---|
| src.main | Compose Game, Renderer and InputManager; import does not open a window |
| Game | Display lifecycle, input buffering, fixed-step coordination, explicit states and fresh-run reset |
| FixedStepTimer / LoopStats | Capped time accumulation and immutable diagnostics/animation time |
| InputManager / InputFrame | Translate SDL events; fresh jump/fire/restart edges, held movement and focus clearing |
| Player / PlayerView | Motion, facing, health/immunity, grounded jump, respawn and render snapshot |
| Platform / Coin / Goal | Immutable AABB data for solids and triggers |
| EnemyDefinition / Enemy / EnemyView | Immutable patrol blueprint, fresh runtime patrol and render snapshot |
| Projectile | Mutable horizontal shot motion/lifetime with immutable bounds snapshots |
| LevelDefinition / Level | Immutable authored data; fresh entities, remaining coins, score, shots, cooldown and safe spawn |
| CollisionManager / PhysicsSystem | Nearest crossed solid faces on X then gravity/Y; grounded/support response |
| DamageSystem | Fall priority and one eligible contact hit per update |
| ProjectileSystem | Cooldown, one-shot firing, first-hit sweeps and enemy removal |
| Renderer / GameArt / HUD | Read-only composition, cached local PNGs/fonts, simulation-time animation and interface |

Tests are flat modules under `tests/`, not the originally proposed unit/integration/system subfolders. This keeps the educational project simple. Source modules are grouped under game, entities, levels, systems and ui. Original art is under assets; the optional documentation server is separate from the game runtime.

## Update order

1. Poll input once per frame. Quit has priority in every state. Fresh R restarts only in terminal states, returning before old elapsed time/input can affect the new run.
2. Buffer jump/fire edges until a fixed update; clear on focus loss, fall/terminal transition as applicable, and restart.
3. In PLAYING: tick immunity and fire cooldown, consume jump, resolve player motion, advance enemies, then process fall.
4. A fall removes one health even during immunity, respawns if alive with reset motion/facing and fresh immunity, preserves score/coins, and clears shots. Skip all other triggers that step.
5. Otherwise collect coins, try buffered fire, step projectiles, and apply contact damage from surviving enemies.
6. Health zero enters GAME_OVER. Otherwise goal overlap enters WON. Coins are optional; nonlethal damage may coexist with victory, while lethal damage takes priority.
7. GAME_OVER/WON freeze gameplay and animation time. Input, drawing, frame pacing and quit remain active. Clear time backlog and pending actions.
8. Restart builds a fresh default Level: player/health/immunity/facing, four coins/zero score, original enemy patrol, goal, no shots/zero cooldown, cleared input/timer/diagnostics.

## Geometry and presentation

Positions are floats; rendering rounds. Solid crossings use axis-separated swept face checks and a 1e-9-pixel contact tolerance. Trigger overlap is strict. Enemy patrol clamps/reverses at authored left-edge limits. Shots use swept horizontal first hits, with solids winning exact-distance ties; this is not a general rigid-body solver. Safe authored sizes/speeds are covered by tests.

Window 960×540; ground starts at X=120/Y=406, leaving the left pit. Two platforms start at Y=326. Default spawn is (460,350), enemy patrol 520–640, exit (880,326,40,80). Gameplay is a single screen. Decorative artwork does not change collision geometry. GameArt loads/caches original art and bundled fonts per display; HUD presents status and terminal cards. No model imports Pygame except the Game coordinator and input/presentation adapters.

```mermaid
stateDiagram-v2
    [*] --> PLAYING
    PLAYING --> GAME_OVER: health zero
    PLAYING --> WON: goal while alive
    GAME_OVER --> PLAYING: R and fresh Level
    WON --> PLAYING: R and fresh Level
    PLAYING --> [*]: quit
    GAME_OVER --> [*]: quit
    WON --> [*]: quit
```

The original proposed GameSession class remains unimplemented by design; ADR-007 records Game/Level ownership. Projectile mechanics are the explicitly authorized optional extension. [Final QA](../testing/final-qa.md) records verified platform and limits.
