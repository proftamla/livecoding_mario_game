# Architecture Decision Records

ADRs 001–006 were accepted with Phase 2 approval on 2026-11-26. ADRs 007–008 document later implementation refinements, accepted through confirmation of their milestones.

- [ADR-001: Use Pygame for desktop presentation](001-use-pygame.md)
- [ADR-002: Use a small modular architecture](002-modular-architecture.md)
- [ADR-003: Separate gameplay rules from Pygame adapters](003-separate-model-rendering.md)
- [ADR-004: Use fixed steps and axis-separated swept solid collisions](004-collision-and-timing.md)
- [ADR-005: Use explicit states and replace the run on restart](005-game-state-and-restart.md)
- [ADR-006: Use immutable level definitions and central configuration](006-level-data-and-configuration.md)

- [ADR-007: Incremental run-state ownership](007-run-state-ownership.md) — implemented in Milestone 9; milestone confirmed.

- [ADR-008: Original artwork and cached presentation](008-artwork-and-presentation.md) — Milestone 12, milestone confirmed.

- [ADR-009: Native runtime compatibility](009-native-runtime-compatibility.md) — final QA selected pygame-ce 2.5.8 after the legacy wheel failed the long soak.
