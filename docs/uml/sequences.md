# Sequence views — delivered implementation

## Initialization — FR-001

```mermaid
sequenceDiagram
    actor Player
    participant Main
    participant Game
    participant Level
    participant Renderer
    Player->>Main: Run python -m src.main
    Main->>Game: Construct injected input and renderer
    Game->>Level: from_definition()
    Level-->>Game: Fresh entities and progress
    Game->>Game: Initialize display, fonts and clock
    Game->>Renderer: Draw first frame
    Game->>Game: Continue paced frame loop
```

## Movement and jumping — FR-002 through FR-005

```mermaid
sequenceDiagram
    participant Input as InputManager
    participant Game
    participant Player
    participant Physics as PhysicsSystem
    Input-->>Game: InputFrame direction and jump edge
    Note over Game: Buffer edge until fixed update
    Game->>Player: request_jump() once
    alt Grounded
        Player->>Player: Apply upward velocity
    else Airborne
        Note over Player: No additional jump
    end
    Game->>Physics: step_player(player, dt, solids, direction)
    Physics->>Player: Horizontal speed and facing
    Physics->>Physics: Resolve X, then gravity and Y against solids
    Note over Player: Landing sets grounded, walking off removes support
```

## Coin collection — FR-006 and FR-007

```mermaid
sequenceDiagram
    participant Game
    participant Level
    participant AABB
    participant Renderer
    Game->>Level: collect_coins()
    loop Each remaining coin
        Level->>AABB: Player overlap with coin bounds
        AABB-->>Level: Strict overlap result
    end
    Level->>Level: Remove overlapping coins and add 10 each
    Note over Level: Removed coins cannot score again
    Game->>Renderer: Remaining coins and score
```

## Enemy contact and game over — FR-008 through FR-011

```mermaid
sequenceDiagram
    participant Game
    participant Enemy
    participant Damage as DamageSystem
    participant Player
    Game->>Player: Tick immunity
    Game->>Enemy: step(dt), clamp and reverse patrol
    Game->>Damage: handle_enemy_contact(level)
    alt Contact and vulnerable
        Damage->>Player: take_damage()
        Player->>Player: Health minus one, immunity one second
    else No contact or immune
        Note over Player: Health unchanged
    end
    alt Health is zero
        Game->>Game: state = GAME_OVER
        Note over Game: Further gameplay updates do nothing
    end
```

Falls are checked before coins/projectiles/contact: a fall bypasses immunity, removes one point and respawns only if health remains. It preserves coin progress, clears shots and skips the other triggers that step. Coin and projectile processing precede contact with surviving enemies.

## Restart — FR-012

```mermaid
sequenceDiagram
    actor Player
    participant Input as InputManager
    participant Game
    participant Level
    participant Renderer
    Player->>Input: Fresh R press
    Input-->>Game: restart_pressed
    alt GAME_OVER or WON
        Game->>Level: from_definition(), replace old Level
        Game->>Input: reset held keys
        Game->>Game: Clear input, pending actions, timer and diagnostics
        Game->>Game: state = PLAYING
        Game->>Renderer: Fresh run without old frame updates
    else PLAYING
        Note over Game: Ignore restart request
    end
```

## Victory — FR-013

```mermaid
sequenceDiagram
    participant Game
    participant Damage as DamageSystem
    participant Level
    participant Renderer
    Game->>Damage: Check fall
    alt No fall
        Game->>Level: Coins and projectile processing
        Game->>Damage: Contact from surviving enemies
        alt Health zero
            Game->>Game: GAME_OVER
        else Alive and goal overlap
            Game->>Game: WON
        end
    else Fall
        Note over Game: Skip goal this step
    end
    Game->>Renderer: Scene, HUD and outcome
    Note over Game: Terminal states freeze simulation and animation
```

## Projectiles — optional FR-016

```mermaid
sequenceDiagram
    participant Input as InputManager
    participant Game
    participant Shots as ProjectileSystem
    participant Level
    Input-->>Game: Fresh F edge
    Note over Game: Buffer until fixed update
    Game->>Shots: Tick cooldown
    Game->>Shots: try_fire(level) after player physics and fall check
    alt Ready and alive
        Shots->>Level: Add shot in last facing direction
    end
    Game->>Shots: step(level, dt)
    Shots->>Shots: Nearest crossed solid or enemy face
    alt Solid first or tied
        Shots->>Level: Consume shot
    else Enemy first
        Shots->>Level: Consume shot and remove one enemy
    else No hit
        Shots->>Level: Move shot, expire by lifetime or bounds
    end
```

## Presentation — FR-014

```mermaid
sequenceDiagram
    participant Game
    participant Renderer
    participant Art as GameArt
    participant HUD
    Game->>Renderer: Immutable views and simulation time
    opt New display
        Renderer->>Art: Load and cache local PNGs and fonts
    end
    Renderer->>Art: Draw scene and simulation-time poses
    Renderer->>HUD: Score, coins, hearts, controls and state card
    Note over Renderer: No gameplay mutation
```
