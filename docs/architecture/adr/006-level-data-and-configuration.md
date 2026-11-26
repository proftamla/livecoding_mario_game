# ADR-006: Use immutable level definitions and central configuration

Status: Accepted with Phase 2 approval on 2026-11-26.
Date: 2026-11-26.

## Context

A single authored level and simple tuning must be understandable without extra dependencies.

## Decision

Store initial level definitions as immutable Python data and create fresh runtime entities from them. Keep gameplay constants in game/config.py. Use a single viewport initially.

## Alternatives considered

JSON requires loading/validation before it benefits a one-level MVP; an editor or scrolling camera expands scope.

## Consequences

Changing authored data requires a source edit. Verify safe spawn, patrol bounds and exit reachability; a future data format or camera needs its own reviewed decision.

## Validation

Review against the architecture and UML, then verify the relevant requirements using [the verification plan](../../testing/verification-plan.md). This record does not claim implementation or test completion.
