# Mermaid UML index

- [Use case view](use-cases.md)
- [Class view](classes.md)
- [Sequence views](sequences.md): initialization, movement/jumping, coins, enemy damage/game over, restart, victory, projectiles and presentation
- [Activity view](activity.md): main loop, fall, goal and terminal transitions
- [Component view](components.md)

Mermaid blocks are maintained directly in Markdown for GitHub rendering. Use-case, activity and component views use labeled flowcharts; class and sequence diagrams use dedicated Mermaid syntax.

These views describe the delivered implementation. Game owns explicit states; Level owns run data. The originally proposed GameSession wrapper is documented as a deferred extraction in ADR-007, not a class implemented in the repository.
