# Activity view — main loop

```mermaid
flowchart TD
    Start([Launch]) --> Init[Fresh Level, input and timing]
    Init --> Poll[Poll input and pace frame]
    Poll --> Quit{Quit requested?}
    Quit -->|Yes| Cleanup[Release display and fonts]
    Cleanup --> End([Exit])
    Quit -->|No| Restart{Terminal and fresh R?}
    Restart -->|Yes| Reset[Replace run, clear input and backlog]
    Reset --> Draw[Draw scene, HUD and outcome]
    Restart -->|No| State{PLAYING?}
    State -->|No| Draw
    State -->|Yes| Fixed{Fixed update due?}
    Fixed -->|No| Draw
    Fixed -->|Yes| Motion[Tick timers, move player, advance enemies]
    Motion --> Fall{Below fall boundary?}
    Fall -->|Yes| Recover[Damage, respawn if alive, clear shots]
    Fall -->|No| Triggers[Coins, firing, shots, surviving-enemy contact]
    Recover --> Health{Health zero?}
    Triggers --> Health
    Health -->|Yes| Lose[GAME_OVER]
    Health -->|No| Goal{No fall and goal overlap?}
    Goal -->|Yes| Win[WON]
    Goal -->|No| Fixed
    Lose --> Draw
    Win --> Draw
    Draw --> Poll
```

Terminal states freeze gameplay and animation but keep restart/quit available. The timer caps catch-up at 12 updates per frame. This flowchart is an activity representation using Mermaid's supported syntax.
