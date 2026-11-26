# ADR-002: Use a small modular architecture

Status: Accepted with Phase 2 approval on 2026-11-26.
Date: 2026-11-26.

## Context

The project must demonstrate understandable responsibilities rather than a single large file.

## Decision

Separate game orchestration, entities, levels, systems and UI. Prefer composition and explicit calls; no common entity superclass until shared behavior justifies one.

## Alternatives considered

A monolithic script is initially short but couples responsibilities. An ECS or dependency injection framework adds teaching overhead.

## Consequences

More files require clear navigation, but features can be introduced one milestone at a time. The class diagram is a target design, not an instruction to implement all classes immediately.

## Validation

Review against the architecture and UML, then verify the relevant requirements using [the verification plan](../../testing/verification-plan.md). This record does not claim implementation or test completion.
