# Use case view

```mermaid
flowchart LR
    Player["Actor: Player"]
    Owner["Actor: Project owner"]
    Developer["Actor: Developer / learner"]
    Visitor["Actor: GitHub visitor"]
    subgraph System["Platform adventure and project"]
        Start([Launch game])
        Move([Move left or right])
        Jump([Jump onto platforms])
        Coins([Collect coins and view score])
        Enemy([Avoid enemies and manage health])
        End([View victory or game over])
        Restart([Restart run])
        Quit([Exit game])
        Setup([Read setup and run locally])
        Test([Run and review tests])
        Review([Review phase deliverables])
    end
    Player --> Start
    Player --> Move
    Player --> Jump
    Player --> Coins
    Player --> Enemy
    Player --> End
    Player --> Restart
    Player --> Quit
    Owner --> Review
    Developer --> Setup
    Developer --> Test
    Visitor --> Setup
```

Runtime actor: Player. Other actors interact with project artifacts rather than in-game features. Browser gameplay and optional shooting are excluded from this MVP view. Traceability: FR-001 through FR-015 and US-010 documentation/setup needs.
