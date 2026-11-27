# Architecture overview

Status: APPROVED target architecture. Milestone 5 implements input, player motion, level surfaces and solid collisions. Remaining gameplay components are future work; see the implementation notes for current coverage.

## Style and dependency direction

Use a single-process desktop game with a small composition root and a deterministic gameplay model. Pygame handles the window, events, clock and drawing through adapters. Gameplay entities contain plain Python state and do not initialize a display, read keys, or draw themselves. No network server, database, engine framework, event bus or entity-component framework is needed.

Dependency direction: main → Game → Session/systems/entities and input/rendering adapters. Rendering reads gameplay state; the model never imports rendering or input adapters. Level definitions provide immutable configuration; every run creates fresh mutable objects. See [component view](../uml/components.md).

## Components and class responsibilities

| Component | Responsibility / important data | Main operations | Boundary |
|---|---|---|---|
| Game | Application lifecycle, running flag, clock accumulator, current session | run, process_frame, restart, shutdown | Owns adapters and session; orchestrates updates, not physics rules |
| GameState | Enum: PLAYING, GAME_OVER, WON | Enum values only | No state-class hierarchy needed |
| GameSession | Current run: state, level, score | step, restart, apply_damage | Coordinates rules; creates no window |
| InputManager | Translate Pygame events and held keys | poll | Produces InputFrame; contains no gameplay rules |
| InputFrame | Horizontal axis, jump/restart/quit edge requests | Immutable value record | Opposite direction keys cancel |
| Player | Float position, velocity, size, grounded, health, immunity timer | set_horizontal, request_jump, tick_immunity, respawn | Owns player data and simple rules |
| Platform | Static solid AABB | Bounds only | Same object type for ground and raised platforms |
| Coin | Bounds, value, collected flag | collect | Once per run; collection is idempotent |
| Enemy | Position, patrol limits, speed, direction | step | Horizontal patrol; no defeat mechanics |
| Goal | Exit bounds | Bounds only | Victory trigger |
| AABB | Float rectangle geometry | overlaps | Shared value object, not an entity superclass |
| CollisionManager | Solid movement resolution and trigger queries | move_and_resolve, overlaps | Pure geometry; no score or state ownership |
| PhysicsSystem | Horizontal movement, gravity, vertical movement | step_player | Delegates solid resolution; no rendering |
| LevelDefinition | Spawn, solid geometry, coin/enemy/goal definitions, world bounds | build | Immutable blueprint in Python data initially |
| Level | Fresh player, platforms, coins, enemies, goal, bounds | from_definition | Runtime object composition |
| Renderer | Pygame scene shapes and final overlays | draw | Reads session; never modifies model |
| UI | Score, health, controls, terminal messages | draw | Pygame adapter used by Renderer |
| Projectile | Deferred optional feature | Not designed for MVP | Requires separate requirement/design approval |

Use composition and simple data records instead of inheritance until actual shared behavior justifies it. Entity classes need not inherit from Pygame Sprite. Level exclusively owns runtime entities; systems receive temporary references to them. Game aggregates injected adapters, allowing test doubles. See [class view](../uml/classes.md).

## Proposed structure

```text
livecoding_mario_game/
├── README.md
├── requirements.txt              # runtime dependency versions, set in Milestone 1
├── requirements-dev.txt          # pytest and any justified development tools
├── .gitignore
├── .vscode/                     # reproducible launch/settings, added during setup
├── docs/
│   ├── requirements/
│   ├── architecture/adr/
│   ├── uml/
│   └── testing/
├── src/
│   ├── main.py                  # composition root; eventual command: python -m src.main
│   ├── __init__.py
│   ├── game/                    # game.py, session.py, state.py, config.py
│   ├── entities/                # player.py, platform.py, coin.py, enemy.py, goal.py
│   ├── levels/                  # definition.py, level.py, level_one.py
│   ├── systems/                 # input_manager.py, input_frame.py, physics.py, collision.py, geometry.py
│   └── ui/                      # renderer.py, hud.py
├── tests/
│   ├── unit/
│   ├── integration/
│   └── system/
└── assets/
    ├── images/
    ├── sounds/
    └── fonts/
```

All source package directories will have __init__.py when created. This keeps the requested src layout and permits a simple module launch from the repository root without path manipulation. Extra development dependencies are separated from runtime requirements. Renderer sits with UI because it shares the Pygame presentation boundary; a separate rendering package is unnecessary for this MVP. Add only files needed by each milestone; this tree is not a request to implement them now.

## Frame and simulation contract

1. Poll events once per rendered frame. Quit/window-close/Escape takes priority everywhere. R restarts only in terminal states; restart replaces the entire session before further updates.
2. Convert held direction keys to -1, 0 or +1. Space is a key-down edge, not repeated jumps from a held key. Ignore OS key-repeat jump events.
3. Accumulate elapsed seconds, capped at 0.1 seconds per frame; advance fixed 1/120-second simulation steps, at most 12 per frame. Discard excess backlog. Render toward 60 FPS. These timing constants are proposed design values, not measured performance claims.
4. Buffer a jump edge until the first simulation step, consume it once, and discard it if airborne. Terminal-state inputs do not carry into a restarted run.
5. Each PLAYING step: decrease immunity timer; set horizontal velocity; accept grounded jump; resolve horizontal motion; apply gravity and resolve vertical motion; advance enemies; process fall; process coin triggers; process enemy damage; if alive, process goal.
6. GAME_OVER and WON freeze simulation, score and timers. Poll input and render continue so restart and exit work. No pause state in MVP.

Simulation time drives immunity, making tests repeatable. A jump impulse is negative Y; gravity is positive Y. Reset grounded before vertical resolution and set it only on downward contact. Rendering rounds coordinates but does not overwrite float positions. Constants for speeds, jump impulse, gravity and terminal fall speed are tuned during their milestones and recorded centrally.

## Collision, damage and completion rules

- Axis-aligned rectangles; strict overlap for triggers. Solid contact may meet at edges without penetration.
- Axis-separated movement: resolve X against solid faces, then Y. Use previous edge positions and swept face crossing over each axis displacement, selecting the nearest blocking face. This prevents passing through a thin platform in one step. Side walls are solids; the lower boundary is a fall trigger, not a floor closing every pit.
- Enemy patrol clamps to its endpoints and reverses; enemies are placed on safe authored paths and do not use player gravity. Dynamic enemy/coin/goal overlap is checked at simulation steps; authored sizes and speeds must prevent trigger tunneling and are verified in integration tests.
- One step can remove at most one health point. Enemy contact during immunity causes no damage. Multiple simultaneous enemy contacts cannot stack damage.
- A fall always removes one point even during immunity; when health remains, reset position/velocity/grounding at a safe spawn and grant 1 second immunity. Skip other triggers for that step. Preserve coins and score on this respawn.
- At zero health enter GAME_OVER immediately. Otherwise goal overlap enters WON. Lethal damage takes precedence over victory in the same step. Nonlethal enemy contact can coexist with victory. A coin touched in the same step as lethal contact is collected first, consistently with the declared update order.
- Restart constructs a fresh Level and GameSession from LevelDefinition: health 3, score 0, timer 0, spawn position, zero velocity, new coins and original enemy patrol states. It also clears input edges and clock backlog.

## Game-state transitions

```mermaid
stateDiagram-v2
    [*] --> PLAYING: initialize fresh session
    PLAYING --> GAME_OVER: health reaches zero
    PLAYING --> WON: reach goal while alive
    GAME_OVER --> PLAYING: R / fresh session
    WON --> PLAYING: R / fresh session
    PLAYING --> [*]: quit
    GAME_OVER --> [*]: quit
    WON --> [*]: quit
```

No disk persistence or high-score storage is required. Resource setup/cleanup belongs to Game; use guaranteed cleanup on normal exit or an error. Do not swallow unexpected errors: report a useful traceback during development and debug the cause.

## Verification and unresolved environment details

[Traceability](../testing/verification-plan.md) defines planned checks, not completed tests. Exact dependency versions, OS scope, reference hardware, window size and tuned movement constants will be established during approved milestones. Initial level design should fit a single viewport; camera scrolling is outside MVP. Verify jump reachability and safe spawn before accepting the level.

## Milestone 2 refinement

Game delegates fixed-step accumulation to FixedStepTimer (`src/game/timing.py`). A frozen LoopStats record (`src/game/loop_stats.py`) conveys diagnostic state to Renderer. Game.update is the future gameplay hook; it currently advances diagnostics only. No new dependency or gameplay subsystem is introduced. See [implementation details](../implementation/milestone-2.md).

## Milestone 3 refinement

Player is now a plain Python entity. InputManager maintains held keys from SDL key-down/up events, clears them on focus changes and emits immutable InputFrame data. PlayerView is an immutable render snapshot. Game temporarily owns the Player directly; Level ownership remains the target for the later level milestone. The renderer reads snapshots, not mutable input state. This slice implements only horizontal movement and window-edge clamping, not physics/platform collisions.

## Milestone 4 refinement

PhysicsSystem now applies vertical acceleration, a downward velocity cap and a scalar floor constraint. Player.request_jump requires grounded state. InputFrame carries a Space press edge and a focus-loss signal; Game retains a pending edge until one fixed update, consumes it even if airborne, and clears it on focus loss. Raised-platform geometry and CollisionManager remain Milestone 5 work. This temporary floor allows independent vertical-motion verification without implementing the next milestone early.

## Milestone 5 refinement

Level now owns the Player and immutable Platform surfaces built from LevelDefinition. CollisionManager resolves swept face crossings on X then Y, and PhysicsSystem handles velocity/support responses. The scalar floor special case and direct window clamp were replaced by ground/side rectangles. Initial spawn penetration is rejected; initial support is derived from geometry. Contact uses a 1e-9-pixel rounding tolerance. Coins/enemies/triggers remain later work. Earlier milestone sections are implementation history.

## Optional extension — Milestone 11

Owner confirmed Milestone 10 and explicitly requested projectile mechanics on 2026-11-27. Original MVP exclusions above remain historical baseline decisions. ProjectileSystem and Level-owned shots now implement FR-016; details and design are in [Milestone 11](../implementation/milestone-11.md). Shots update after falls/coins and before enemy contact damage; first hit removes an enemy, score remains coin-only. Owner review pending before Milestone 12.
