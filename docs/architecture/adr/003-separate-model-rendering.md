# ADR-003: Separate gameplay rules from Pygame adapters

Status: Accepted with Phase 2 approval on 2026-11-26.
Date: 2026-11-26.

## Context

Important logic needs deterministic tests without a visible game window.

## Decision

Use plain Python gameplay objects and float AABBs. Input produces plain data; Renderer only reads the model. Pygame imports remain in adapters and application bootstrap.

## Alternatives considered

Pygame sprites can combine state and drawing conveniently, but would make this project’s teaching and testing boundaries less explicit.

## Consequences

Geometry and state tests need no display mocks. Adapter checks remain integration/manual work. Avoid introducing a large abstraction layer.

## Validation

Review against the architecture and UML, then verify the relevant requirements using [the verification plan](../../testing/verification-plan.md). This record does not claim implementation or test completion.
