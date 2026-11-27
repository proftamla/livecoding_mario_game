# Component view — delivered implementation

```mermaid
flowchart TD
    Main[Composition root: src.main] --> Game[Game: loop and explicit states]
    Game --> Input[InputManager: SDL to InputFrame]
    Game --> Timer[FixedStepTimer and LoopStats]
    Game --> Level[Level and immutable LevelDefinition]
    Game --> Physics[PhysicsSystem and CollisionManager]
    Game --> Damage[DamageSystem]
    Game --> Shots[ProjectileSystem]
    Game --> Render[Renderer]
    Level --> Entities[Player, Enemy, Coin, Platform, Goal, Projectile]
    Physics --> Entities
    Damage --> Level
    Shots --> Level
    Render --> Art[GameArt: cached PNGs and animation]
    Render --> HUD[HUD: status and outcome cards]
    Render -. reads snapshots .-> Entities
    Input --> SDL[Pygame events, display, fonts and clock]
    Art --> SDL
    HUD --> SDL
    Game --> SDL
```

Arrows indicate dependencies/calls; rendering only reads model values. Game owns state and Level owns run data (ADR-007); there is no implemented GameSession class. Plain geometry/entities/rule systems can be tested without a visible display. This flowchart represents components because Mermaid has no native UML component syntax.
