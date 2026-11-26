# ADR-001: Use Pygame for desktop presentation

Status: Accepted with Phase 2 approval on 2026-11-26.
Date: 2026-11-26.

## Context

The approved stack requires Python and Pygame with simple graphical placeholders.

## Decision

Use Pygame for window lifecycle, events, timing and drawing. Keep gameplay rules in ordinary Python.

## Alternatives considered

A browser framework or larger game engine would change the approved stack and add unnecessary scope.

## Consequences

Local desktop execution is straightforward; browser delivery would require separate requirements. Verify supported versions in Milestone 1.

## Validation

Review against the architecture and UML, then verify the relevant requirements using [the verification plan](../../testing/verification-plan.md). This record does not claim implementation or test completion.
