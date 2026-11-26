# Sequence views

## Initialization — FR-001

```mermaid
sequenceDiagram
    actor Player
    participant Main
    participant Game
    participant Pygame
    participant Definition as LevelDefinition
    participant Session as GameSession
    participant Renderer
    Player->>Main: Launch documented command
    Main->>Game: Construct adapters and configuration
    Game->>Pygame: Initialize display and clock
    Game->>Definition: build()
    Definition-->>Game: Fresh Level with entities
    Game->>Session: Create(level, PLAYING, score=0)
    Game->>Renderer: draw(session)
    Game->>Game: Enter frame loop
```

## Movement and jumping — FR-002 through FR-005

```mermaid
sequenceDiagram
    actor Player
    participant Input as InputManager
    participant Game
    participant Session as GameSession
    participant Hero as PlayerModel
    participant Physics as PhysicsSystem
    participant Collision as CollisionManager
    participant Renderer
    Player->>Input: Held direction and Space key-down
    Input-->>Game: InputFrame(axis, jump edge)
    Game->>Session: step(input, fixed_dt)
    Session->>Hero: Set horizontal velocity
    alt Grounded and jump edge
        Session->>Hero: request_jump()
        Note over Hero: Set negative vertical velocity
    else Airborne
        Note over Hero: Consume edge without extra jump
    end
    Session->>Physics: step_player(hero, solids, dt)
    Physics->>Collision: Resolve horizontal swept motion
    Physics->>Hero: Apply gravity
    Physics->>Collision: Resolve vertical swept motion
    Collision-->>Physics: Resolved position, velocity, grounded
    Game->>Renderer: draw(session)
```

## Coin collection — FR-006 and FR-007

```mermaid
sequenceDiagram
    participant Session as GameSession
    participant Collision as CollisionManager
    participant Coin
    participant Renderer
    participant UI
    Session->>Collision: Query player and active coins
    Collision-->>Session: Overlapping coin
    Session->>Coin: collect()
    alt First collection
        Coin-->>Session: Value 10 and mark collected
        Session->>Session: Add value to score
    else Already collected
        Coin-->>Session: Value 0
    end
    Renderer->>UI: Draw current score
    Note over Renderer: Collected coins are not drawn
```

## Enemy contact, damage and game over — FR-008 through FR-011

```mermaid
sequenceDiagram
    participant Session as GameSession
    participant Enemy
    participant Collision as CollisionManager
    participant Hero as PlayerModel
    participant Renderer
    Session->>Enemy: step(dt), clamp and reverse at patrol ends
    Session->>Collision: Query enemy overlap
    Collision-->>Session: Contact result
    alt Contact and immunity expired
        Session->>Session: apply_damage(enemy)
        Session->>Hero: Remove one health, clamp at zero
        alt Health is zero
            Session->>Session: state = GAME_OVER
        else Health remains
            Session->>Hero: immunity_remaining = 1 second
        end
    else Immune or no contact
        Note over Hero: No health change
    end
    Session->>Session: Check goal only if alive
    Renderer->>Session: Read state and health
    Note over Renderer: Show game-over overlay when terminal
```

A fall precedes these triggers: it removes one health even during immunity, respawns if alive, and skips remaining triggers for that step. Terminal states receive no further simulation steps.

## Restart — FR-012

```mermaid
sequenceDiagram
    actor Player
    participant Input as InputManager
    participant Game
    participant Definition as LevelDefinition
    participant Session as GameSession
    participant Renderer
    Player->>Input: Press R
    Input-->>Game: restart_pressed
    alt Current state is GAME_OVER or WON
        Game->>Definition: build()
        Definition-->>Game: New Level and fresh entities
        Game->>Session: Replace run with PLAYING, score=0
        Game->>Input: clear_edges()
        Game->>Game: Clear accumulated time
        Game->>Renderer: draw(new session)
    else PLAYING
        Note over Game: Ignore restart request
    end
```
