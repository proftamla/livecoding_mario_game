# ADR-005: Use explicit states and replace the run on restart

Status: Accepted with Phase 2 approval on 2026-11-26.
Date: 2026-11-26.

## Context

Game over and victory stop gameplay but still accept restart and quit. Restart must reset all mutable state.

## Decision

Use PLAYING, GAME_OVER and WON enum values. GameSession owns a run; Game replaces it and builds a fresh Level from immutable definitions on restart.

## Alternatives considered

Distributed Boolean flags allow contradictory states. A separate class per state adds little value for three simple states. Mutating each existing object to reset risks missing fields.

## Consequences

State transitions remain easy to inspect. Input buffers and elapsed-time backlog must also be cleared, outside the session. No pause or menu state is included.

## Validation

Review against the architecture and UML, then verify the relevant requirements using [the verification plan](../../testing/verification-plan.md). This record does not claim implementation or test completion.
