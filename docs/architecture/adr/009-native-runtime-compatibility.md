# ADR-009 — Native runtime compatibility verification

Date: 2026-11-27. Status: selected by final QA after the complete 15-minute native soak passed.

Context: the original Pygame 2.6.1 wheel (SDL 2.28.4) passed short native checks but an isolated long run exited with SIGSEGV in pgSurface_Blit after 190 logged restarts. A concurrent native run had previously reported an unsupported blit. The low-level root cause is not established.

Decision: pin Pygame Community Edition 2.5.8, providing the same `pygame` import/API with SDL 2.32.10, in an independent environment. All 187 application tests pass without game-code changes. The complete 15-minute native reliability/performance retest passed; its raw results are retained in final-ce-native-results.json. Never install pygame and pygame-ce together in one environment because both supply the pygame module.

Sources: [maintainer repository](https://github.com/pygame-community/pygame-ce), [release history](https://github.com/pygame-community/pygame-ce/releases), [PyPI distribution](https://pypi.org/project/pygame-ce/).

Consequences: pin pygame-ce rather than pygame, document upgrade steps, repeat fresh-install verification, preserve legacy failure evidence and avoid claiming support for the old wheel on this platform. This retains the Pygame programming model; the runtime change is a QA compatibility correction, not a gameplay redesign. A passing retest is evidence for the selected configuration, not proof of the original crash's root cause.
