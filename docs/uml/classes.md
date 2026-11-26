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
        +int value
        +bool collected
        +collect() int
    }
    class Enemy {
        +float x
        +float y
        +float speed
        +int direction
        +float patrol_min
        +float patrol_max
        +step(dt)
    }
    class Goal {
        +AABB bounds
    }
    class LevelDefinition {
        +tuple spawn
        +tuple platforms
        +tuple coin_definitions
        +tuple enemy_definitions
    }
    class Level {
        +tuple platforms
        +tuple solids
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
        +draw(surface, stats, player, platforms)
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

Implementation status after Milestone 5: LevelDefinition, Level, Platform, AABB and CollisionManager now exist alongside input, timing and Player motion. Level owns the player and shares immutable surface data from its blueprint. PhysicsSystem resolves X/gravity/Y against explicit solids; Renderer accepts surface, LoopStats, PlayerView and platform geometry. GameSession, coins, score, enemies, health and terminal/restart behavior remain target design. Platform rendering reads the same bounds used by collision detection.
