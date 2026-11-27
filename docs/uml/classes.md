# Class views — delivered implementation

## Game and level ownership

```mermaid
classDiagram
    class Game {
        +GameState state
        +bool pending_jump
        +bool pending_fire
        +run()
        +process_frame(elapsed, fps, input)
        +update(dt)
        +restart() bool
    }
    class GameState {
        <<enumeration>>
        PLAYING
        GAME_OVER
        WON
    }
    class Level {
        +Player player
        +tuple platforms
        +tuple coins
        +tuple enemies
        +Goal goal
        +tuple projectiles
        +int score
        +float fire_cooldown
        +from_definition(definition) Level
        +collect_coins() int
    }
    class LevelDefinition {
        +tuple spawn
        +tuple platforms
        +tuple coins
        +tuple enemies
        +Goal goal
    }
    Game "1" *-- "1" Level
    Game --> GameState
    Level ..> LevelDefinition : builds fresh runtime state
    Level "1" *-- "1" Player
    Level "1" *-- "0..*" Enemy
    Level "1" *-- "0..*" Projectile
    Level --> Coin : remaining immutable values
    Level --> Platform : immutable surfaces
    Level --> Goal : immutable trigger
```

Filled diamonds show runtime ownership. Immutable blueprint values may be safely shared; mutable players, enemies and projectiles are run-specific. The earlier proposed GameSession wrapper was not extracted (ADR-007).

## Motion and rules

```mermaid
classDiagram
    class Player {
        +float x
        +float y
        +float vx
        +float vy
        +bool grounded
        +int facing
        +int health
        +float immunity_remaining
        +request_jump() bool
        +take_damage(bypass_immunity) bool
        +respawn(spawn, grounded)
        +snapshot() PlayerView
    }
    class Enemy {
        +EnemyDefinition definition
        +float x
        +int direction
        +step(dt)
        +snapshot() EnemyView
    }
    class Projectile {
        +float x
        +float y
        +float vx
        +float remaining
        +AABB bounds
    }
    class AABB {
        +float x
        +float y
        +float width
        +float height
        +overlaps(other) bool
    }
    PhysicsSystem --> CollisionManager : resolves solids
    CollisionManager ..> AABB : checks crossed faces
    PhysicsSystem --> Player : updates motion
    DamageSystem --> Level : fall and enemy triggers
    ProjectileSystem --> Level : shots and first-hit removal
    Player ..> AABB
    Enemy ..> AABB
    Projectile ..> AABB
```

## Input, timing and presentation

```mermaid
classDiagram
    Game "1" o-- "1" InputManager : injected
    Game "1" o-- "1" Renderer : injected
    Game "1" *-- "1" FixedStepTimer
    Game --> LoopStats
    InputManager ..> InputFrame : produces
    InputFrame : +int horizontal
    InputFrame : +bool jump_pressed
    InputFrame : +bool fire_pressed
    InputFrame : +bool restart_pressed
    InputFrame : +bool quit_requested
    InputFrame : +bool focus_lost
    Renderer "1" *-- "1" GameArt : caches per display
    Renderer "1" *-- "1" HUD
    Renderer ..> LoopStats : simulation animation time
    Renderer ..> PlayerView : read only
    Renderer ..> EnemyView : read only
    GameArt ..> PlayerView : poses and facing
    HUD ..> PlayerView : health and immunity
```

Open diamonds indicate injected adapters. Frozen InputFrame, PlayerView, EnemyView, LoopStats and AABB records carry values across boundaries. No artificial entity inheritance tree is needed. The rule models do not depend on drawing.
