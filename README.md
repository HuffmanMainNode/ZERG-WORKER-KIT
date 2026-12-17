# Zerg Worker Kit

Portable role and skill manifests for Zerg Coding workers.

The Worker Kit defines reusable capabilities independently of any one model or orchestration runtime. A skill is a constrained work package, not an unrestricted persona prompt.

## Skill families

- Intent: requirements extraction, ambiguity detection, acceptance criteria.
- Planning: decomposition, dependency analysis, parallelization.
- Engineering: implementation, debugging, refactoring, architecture.
- Collaboration: handoff, coordination, conflict resolution.
- Context: project-state retrieval, decision preservation, context packaging.
- Testing: unit, integration, runtime, visual regression.
- Verification: evidence production, independent review, claim checking.
- Recovery: checkpoint, rollback, reassignment, interrupted work.
- Security: threat modeling, secret handling, permission review.
- Resource awareness: workload sizing, budgets, backpressure.
- Creative iteration: reference interpretation, prototyping, playtesting.
- Learning: correction classification and skill improvement.

## Manifest requirements

Each skill must declare ID, version, compatible ZCS versions, required context, tools, permissions, inputs, outputs, failure conditions, verification method, and approval requirements.

## Status

Initial taxonomy and manifest requirements. Runtime-specific skill execution remains the responsibility of adapters.
