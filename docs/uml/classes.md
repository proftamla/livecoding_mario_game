# Class view

```mermaid
classDiagram
    class Game {
        +bool running
        +FixedStepTimer timer
        +LoopStats stats
        +run()
        +process_frame(elapsed, fps, input_frame)
        +update(dt)
        +restart()
        +shutdown()
    }
    class FixedStepTimer {
        +float accumulator
        +advance(elapsed, update) int
    }
    class LoopStats {
        +int frame_count
        +int update_count
        +float simulation_seconds
        +float fps
    }
    Game "1" *-- "1" FixedStepTimer : owns timing
    Game --> LoopStats : publishes diagnostics
    Renderer ..> LoopStats : reads diagnostics
    class GameState {
        <<enumeration>>
        PLAYING
        GAME_OVER
        WON
    }
    class GameSession {
        +GameState state
        +int score
        +step(input, dt)
        +apply_damage(source)
    }
    class InputManager {
        +poll() InputFrame
        +reset()
        +clear_edges()
    }
    class InputFrame {
        +int horizontal
        +bool jump_pressed
        +bool focus_lost
        +bool restart_pressed
        +bool quit_requested
    }
    class Player {
        +float x
        +float y
        +int width
        +int height
        +float speed
        +float vx
        +float vy
        +bool grounded
        +int health
        +float immunity_remaining
        +set_horizontal(direction)
        +AABB bounds
        +snapshot() PlayerView
        +request_jump()
        +tick_immunity(dt)
        +take_damage(bypass_immunity) bool
        +respawn(spawn)
    }
    class PlayerView {
        +float x
        +float y
        +int width
        +int height
        +float vx
        +float vy
        +bool grounded
        +int health
        +float immunity_remaining
    }
    Player ..> PlayerView : creates snapshot
    Renderer ..> PlayerView : reads geometry
    Game "1" *-- "1" Level : owns current level
    class AABB {
        +float x
        +float y
        +float width
        +float height
        +overlaps(other) bool
    }
    class Platform {
        +AABB bounds
    }
    class Coin {
        +AABB bounds
    }
    class Enemy {
        +float x
        +EnemyDefinition definition
        +int direction
        +AABB bounds
        +step(dt)
        +snapshot() EnemyView
    }
    class Goal {
        +AABB bounds
    }
    class LevelDefinition {
        +tuple spawn
        +tuple platforms
        +tuple coins
        +tuple enemy_definitions
    }
    class Level {
        +tuple platforms
        +tuple solids
        +tuple coins
        +tuple enemies
        +int score
        +collect_coins() int
        +from_definition(definition) Level
    }
    class PhysicsSystem {
        +step_player(player, dt, solids, horizontal)
    }
    class CollisionManager {
        +move_and_resolve(body, solids, axis, delta)
        +overlaps(a, b) bool
    }
    class Renderer {
        +draw(surface, stats, player, platforms, coins, score)
    }
    class UI {
        +draw(surface, score, health, state)
    }
    Game "1" *-- "1" GameSession : current run
    Game "1" o-- "1" InputManager : injected adapter
    Game "1" o-- "1" Renderer : injected adapter
    Game --> LevelDefinition : uses to restart
    InputManager ..> InputFrame : produces
    GameSession ..> InputFrame : consumes
    GameSession --> GameState
    GameSession "1" *-- "1" Level
    Level "1" *-- "1" Player
    Level "1" *-- "1..*" Platform
    Level "1" *-- "0..*" Coin
    Level "1" *-- "1..*" Enemy
    Level "1" *-- "1" Goal
    Level ..> LevelDefinition : reads immutable blueprint
    Game --> PhysicsSystem : current vertical update
    GameSession --> PhysicsSystem
    GameSession --> CollisionManager : trigger queries
    PhysicsSystem --> CollisionManager : solid resolution
    Player ..> AABB : exposes bounds
    Enemy ..> AABB : exposes bounds
    Platform *-- AABB
    Coin *-- AABB
    Goal *-- AABB
    Renderer --> UI
    Renderer ..> GameSession : reads only
```

Filled diamonds indicate exclusive runtime ownership. Open diamonds indicate injected adapters whose lifecycle is managed by the application. Dashed arrows indicate use/creation. No inheritance is proposed: static geometry is shared through AABB composition, not an artificial entity base class. Attributes shown are the important design fields, not exhaustive implementation signatures.

Historical implementation status after Milestone 6: Level owns player, remaining immutable Coins and score. Game.update calls Level.collect_coins after solid physics. Renderer reads geometry and score without mutation. COIN_POINTS is centrally configured as 10. GameSession, enemies, health and terminal/restart behavior remain target design. Runtime platform/coin data can share immutable values between levels; each level owns its remaining tuple and score.

## Milestone 7 implementation detail

```mermaid
classDiagram
    class EnemyDefinition {
        +float x
        +float y
        +float patrol_min
        +float patrol_max
        +float speed
        +int direction
    }
    class Enemy {
        +float x
        +int direction
        +step(dt)
        +snapshot() EnemyView
    }
    class EnemyView {
        +AABB bounds
        +int direction
    }
    Level "1" *-- "0..*" Enemy : fresh patrol state
    Enemy --> EnemyDefinition : immutable settings
    Enemy ..> EnemyView : snapshot
    Renderer ..> EnemyView : read only
    Game --> Enemy : fixed step
```

Milestone 7 supersedes the previous status: Enemy is implemented. EnemyDefinition is immutable and each level creates fresh mutable patrol state. EnemyView keeps drawing separate. GameSession, health, damage and terminal/restart behavior remain future work.

## Milestone 8 damage responsibilities

```mermaid
classDiagram
    class DamageSystem {
        +handle_fall(level) bool
        +handle_enemy_contact(level) bool
    }
    Game --> DamageSystem : ordered triggers
    DamageSystem --> Level : reads entities and spawn
    DamageSystem --> Player : damage and respawn
    Player ..> PlayerView : health and immunity snapshot
    Renderer ..> PlayerView : health HUD and gold cue
```

Current status after Milestone 8: health, immunity and fall recovery are implemented. GameSession, terminal states and restart remain future work. Zero-health terminal processing is deliberately deferred to Milestone 9. Previous implementation status paragraphs are historical.

## Milestone 9 implemented state ownership

```mermaid
classDiagram
    class GameState {
        <<enumeration>>
        PLAYING
        GAME_OVER
    }
    class Game {
        +GameState state
        +restart() bool
        -_start_run()
    }
    Game --> GameState : guards simulation
    Game "1" *-- "1" Level : replaces on restart
    InputManager ..> InputFrame : R press edge
    Renderer ..> GameState : terminal overlay
```

Current status after Milestone 9: explicit game-over state and fresh-run restart are implemented in Game/Level. GameSession remains a possible later extraction (ADR-007). WON and goal behavior remain Milestone 10. Previous status paragraphs and the larger target diagram describe earlier stages or future design.

## Milestone 10 goal and victory

```mermaid
classDiagram
    class Goal {
        +AABB bounds
    }
    class GameState {
        <<enumeration>>
        PLAYING
        GAME_OVER
        WON
    }
    Level --> Goal : immutable exit trigger
    LevelDefinition --> Goal : authored geometry
    Game --> Goal : overlap after damage
    Game --> GameState : terminal outcome
    Renderer ..> Goal : draws same bounds
```

Current implementation after Milestone 10: Goal, WON and victory restart exist. Game owns state as ADR-007 records, while Level owns entities/progress and shares immutable goal geometry. Earlier implementation statuses are historical; GameSession remains a possible extraction rather than an implemented class.

## Milestone 11 projectile extension

```mermaid
classDiagram
    class Projectile {
        +float x
        +float y
        +float vx
        +float remaining
        +AABB bounds
    }
    class ProjectileSystem {
        +tick_cooldown(level, dt)
        +try_fire(level) bool
        +step(level, dt)
    }
    Level "1" *-- "0..*" Projectile : mutable shots
    Level : +float fire_cooldown
    Player : +int facing
    InputFrame : +bool fire_pressed
    Game : +bool pending_fire
    Game --> ProjectileSystem : fixed-step coordination
    ProjectileSystem --> Level : removes hit enemies
    Projectile ..> AABB : immutable render geometry
    Renderer ..> AABB : reads shot bounds
```

Milestone 11 explicitly extends the original MVP. Shots/cooldown are Level-owned, frozen by the common terminal guard and reset with fresh Level construction. Enemy defeat awards no score. Older projectile exclusions are historical.

## Milestone 12 presentation

```mermaid
classDiagram
    class Renderer {
        +draw(scene values)
    }
    class GameArt {
        +background
        +hero
        +enemies
        +fonts
        +terrain(screen, platforms)
        +player(screen, snapshot, seconds)
        +enemy(screen, snapshot, seconds)
    }
    class HUD {
        +draw(screen, art, player, score, coins, state)
    }
    Renderer "1" *-- "1" GameArt : cached per display
    Renderer "1" *-- "1" HUD
    GameArt ..> PlayerView : reads poses and facing
    HUD ..> PlayerView : reads health and immunity
    Renderer ..> LoopStats : animation simulation time
```

Current presentation is implemented with original local PNGs and code-drawn terrain/UI. It reads immutable views; gameplay geometry and state ownership remain unchanged. Previous statuses are historical.
