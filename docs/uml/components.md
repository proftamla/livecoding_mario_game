# Component view

```mermaid
flowchart LR
    Main["Composition root: src.main"]
    subgraph App[Application]
        Game[Game lifecycle and loop]
    end
    subgraph Adapters[Pygame adapters]
        Input[InputManager]
        Render[Renderer and UI]
        PG[Pygame display, events and clock]
    end
    subgraph Model[Gameplay model - no display dependency]
        Session[GameSession and GameState]
        Physics[PhysicsSystem]
        Collision[CollisionManager and AABB]
        Entities[Player, Platform, Coin, Enemy, Goal]
        Level[Level and LevelDefinition]
    end
    Main --> Game
    Game --> Input
    Game --> Render
    Game --> PG
    Input --> PG
    Render --> PG
    Game --> Session
    Game --> Level
    Session --> Physics
    Session --> Collision
    Session --> Entities
    Session --> Level
    Physics --> Collision
    Physics --> Entities
    Entities --> Collision
    Level --> Entities
    Render -->|reads| Session
    Input -->|produces plain input data for| Game
```

Arrows mean depends on or calls; input data flows from the adapter through Game to Session. Rendering reads model state, never the reverse. Geometry is colocated with collision systems but has no entity dependency, preventing a circular import. This flowchart is a component representation rather than native UML component syntax.
