# ADR-004: Use fixed steps and axis-separated swept solid collisions

Status: Accepted with Phase 2 approval on 2026-11-26.
Date: 2026-11-26.

## Context

Jumping, solid platforms and damage must behave consistently and be testable.

## Decision

Use 1/120-second simulation steps with a capped accumulator. Resolve horizontal then vertical solid crossings against nearest blocking faces. Use overlap queries for coins, enemies and goal.

## Alternatives considered

Variable-step overlap-only solid resolution is simpler but can tunnel through platforms on long frames. A full physics engine is unnecessary for axis-aligned platforming.

## Consequences

Document update order and edge contact. Test thin solids, corners and trigger sizes/speeds. Float geometry adds a small amount of code but avoids frame-by-frame integer truncation.

## Validation

Review against the architecture and UML, then verify the relevant requirements using [the verification plan](../../testing/verification-plan.md). This record does not claim implementation or test completion.

## Implementation note — Milestone 2

The timing half of this decision is implemented with FixedStepTimer: 1/120-second steps, 0.1-second input cap and 12-update budget. Game delegates timing arithmetic to this pure helper for deterministic tests. Collision detection is still future work. Rendering receives an immutable LoopStats view until a gameplay session exists.

## Milestone 5 implementation

Static AABB solids now use axis-separated face crossings with nearest-face selection and a 1e-9-pixel contact tolerance. This tolerance fixes fractional-coordinate resting contact without visible gaps. Initial overlap is invalid authoring data and is rejected by Level. See [collision results and defect record](../../testing/milestone-5-results.md).
