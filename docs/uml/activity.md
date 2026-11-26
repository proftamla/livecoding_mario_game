# Activity view — main loop

```mermaid
flowchart TD
    Start([Launch]) --> Init[Initialize adapters and fresh session]
    Init --> Poll[Poll events and held keys]
    Poll --> Quit{Quit requested?}
    Quit -->|Yes| Cleanup[Release Pygame resources]
    Cleanup --> End([Exit])
    Quit -->|No| Restart{Terminal state and R pressed?}
    Restart -->|Yes| Reset[Replace run and clear input/time backlog]
    Restart -->|No| State{PLAYING?}
    Reset --> Draw[Render scene, HUD and state overlay]
    State -->|No| Draw
    State -->|Yes| Acc[Accumulate capped elapsed time]
    Acc --> Step{Fixed step available and within budget?}
    Step -->|No| Draw
    Step -->|Yes| Move[Tick immunity, consume jump edge, set movement]
    Move --> Physics[Resolve X, apply gravity, resolve Y]
    Physics --> Enemies[Advance enemy patrols]
    Enemies --> Fall{Below fall boundary?}
    Fall -->|Yes| Damage[Remove health; respawn if alive]
    Fall -->|No| Coins[Collect coins and update score]
    Coins --> Contact[Apply at most one enemy damage if vulnerable]
    Contact --> Dead{Health zero?}
    Damage --> Dead
    Dead -->|Yes| Over[Set GAME_OVER]
    Dead -->|No| Fell{Fall handled this step?}
    Fell -->|Yes| Consume[Consume fixed time step]
    Fell -->|No| Goal{Overlaps exit?}
    Goal -->|Yes| Won[Set WON]
    Goal -->|No| Consume
    Over --> Draw
    Won --> Draw
    Consume --> Step
    Draw --> Pace[Limit rendering toward 60 FPS]
    Pace --> Poll
```

Flowchart notation represents a UML activity view. Quit has priority; terminal states freeze simulation while input and drawing remain active. Restart clears stale inputs and time. Error exits must also release initialized resources.
