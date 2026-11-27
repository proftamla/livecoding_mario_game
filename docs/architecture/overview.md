# Phase 2 — Architecture and design

Status: APPROVED by project owner on 2026-11-26.
Prerequisite: [approved Phase 1](../requirements/phase-1-requirements.md).
Phase 2 design was approved. Milestone 1 now implements the initial window slice; remaining design elements are future work.

## Deliverables

- [Architecture, responsibilities and module structure](architecture.md)
- [Mermaid UML index](../uml/README.md)
- [Architecture Decision Records](adr/README.md)
- [Requirements traceability and validation design](../testing/verification-plan.md)

## Review checklist

- Responsibilities and dependency direction are understandable for a live demonstration.
- State transitions, update order, collision behavior, damage and restart are unambiguous.
- Required use case, class, sequence, activity and component views are present.
- Every Must requirement maps to a component and planned verification.
- MVP excludes projectiles; no optional behavior is implemented early.
- Environment versions, reference hardware and supported OS are verified in Milestone 1 before implementation proceeds.

Approval record: APPROVED on 2026-11-26. Milestones 1–4 subsequently confirmed. Milestone 5 implements solid platform collisions and awaits confirmation before Milestone 6. See [implementation notes](../implementation/milestone-5.md).

## Optional extension — Milestone 11

Owner confirmed Milestone 10 and explicitly requested projectile mechanics on 2026-11-27. Original MVP exclusions above remain historical baseline decisions. ProjectileSystem and Level-owned shots now implement FR-016; details and design are in [Milestone 11](../implementation/milestone-11.md). Shots update after falls/coins and before enemy contact damage; first hit removes an enemy, score remains coin-only. Owner review pending before Milestone 12.
