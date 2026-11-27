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
    participant Game
    participant Physics as PhysicsSystem
    participant Level
    participant Bounds as AABB
    participant Renderer
    Game->>Physics: step_player(player, dt, solids, horizontal)
    Game->>Level: collect_coins()
    loop Each remaining coin
        Level->>Bounds: player.bounds.overlaps(coin.bounds)
        Bounds-->>Level: overlap result
    end
    Level->>Level: Keep non-overlapping coins
    Level->>Level: score += removed_count * 10
    Note over Level: Removed coins cannot score again
    Game->>Renderer: draw(player, platforms, remaining coins, score)
```

This sequence describes the implemented Milestone 6 behavior. Other sequences include future session/state and restart work.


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

## Implemented health update — Milestone 8

```mermaid
sequenceDiagram
    participant Game
    participant Player
    participant Physics
    participant Damage as DamageSystem
    participant Level
    participant Renderer
    Game->>Player: tick_immunity(dt)
    Game->>Physics: step_player(...)
    Game->>Level: Advance enemies
    Game->>Damage: handle_fall(level)
    alt Player below fall boundary
        Damage->>Player: take_damage(bypass_immunity=True)
        opt Health remains
            Damage->>Player: respawn(authored spawn, support)
        end
        Note over Game: Skip other triggers this step
    else No fall
        Game->>Level: collect_coins()
        Game->>Damage: handle_enemy_contact(level)
        Damage->>Player: take_damage() if overlapping
    end
    Game->>Renderer: Draw snapshot, health and immunity
```

This sequence describes current behavior. Earlier game-over/restart sequences remain the approved target for later milestones.

## Implemented game over and restart — Milestone 9

```mermaid
sequenceDiagram
    actor Player
    participant Input as InputManager
    participant Game
    participant Level
    participant Renderer
    Game->>Level: Process ordered damage triggers
    alt Health reaches zero
        Game->>Game: state = GAME_OVER and clear pending jump
    end
    loop Terminal frames
        Input-->>Game: InputFrame
        Note over Game: No gameplay updates, clear accumulated time
        Game->>Renderer: Draw frozen scene and GAME OVER
    end
    Player->>Input: Fresh R press
    Input-->>Game: restart_pressed = true
    Game->>Game: restart() then _start_run()
    Game->>Level: from_definition(): replace mutable run
    Game->>Input: reset held keys
    Game->>Game: Reset timer, diagnostics, input and enter PLAYING
    Game->>Renderer: Draw fresh run without old frame updates
```

This is the current implementation. Earlier GameSession-based diagrams remain the target abstraction; victory restart is pending Milestone 10.

## Implemented victory — Milestone 10

```mermaid
sequenceDiagram
    participant Game
    participant Damage as DamageSystem
    participant Level
    participant Renderer
    Game->>Damage: handle_fall(level)
    alt No fall
        Game->>Level: collect_coins()
        Game->>Damage: handle_enemy_contact(level)
        alt Health is zero
            Game->>Game: state = GAME_OVER
        else Alive and overlapping goal
            Game->>Game: state = WON
        end
    else Fall occurred
        Note over Game: Skip goal check on this step
    end
    Game->>Renderer: Draw terminal outcome and final score
    Note over Game: Both terminal states freeze gameplay
    Game->>Game: Fresh R press replaces run from either terminal state
```

This implements the agreed lethal-damage priority and optional-coins victory rule. The earlier Milestone 9 restart sequence now applies to either GAME_OVER or WON.

## Implemented shooting — Milestone 11

```mermaid
sequenceDiagram
    actor Player
    participant Input as InputManager
    participant Game
    participant Shots as ProjectileSystem
    participant Level
    participant Damage as DamageSystem
    participant Renderer
    Player->>Input: Fresh F press
    Input-->>Game: fire_pressed
    Note over Game: Buffer until a fixed update
    Game->>Shots: tick_cooldown(level, dt)
    Game->>Game: Player physics and enemy patrol
    Game->>Damage: handle_fall(level)
    alt Fall
        Game->>Level: Clear shots and pending fire
    else No fall
        Game->>Level: collect_coins()
        Game->>Shots: try_fire(level) for buffered edge
        Game->>Shots: step(level, dt)
        Shots->>Level: Consume first-hit shots and remove hit enemies
        Game->>Damage: Contact with surviving enemies
    end
    Game->>Renderer: Draw shot bounds without mutation
```
