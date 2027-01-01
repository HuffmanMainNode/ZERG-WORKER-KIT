# Capability Evidence and Skill Attestation

## Purpose

A worker manifest describes what a human or agent claims it can do. A capability-evidence record captures what has actually been observed, reviewed, disputed, expired, or revoked.

These are separate concepts:

- **Declared capability:** self-description or operator-entered metadata. Useful for candidate discovery, never proof of competence or authorization.
- **Observed evidence:** an artifact, task result, test run, or review record exists and is linked to a subject.
- **Verified evidence:** an independent reviewer has checked the exact artifact and recorded an attributable decision.
- **Authorization:** a separate policy decision granting a worker permission to perform a specific action. Verified skill evidence does not grant permissions.

## Schema

[Capability evidence schema](../schemas/capability-evidence.schema.json) defines a versioned record with:
- stable worker ID and explicit HUMAN, AGENT, or SERVICE principal type;
- skill identifier and bounded capability scope;
- evidence state and evidence kind;
- issuer identity and, for VERIFIED records, reviewer identity and review timestamp;
- exact task, source commit, artifact SHA-256, test-run, and review-record references;
- expiry, dispute, revocation, and privacy classification fields.

VERIFIED records require an independent reviewer, review timestamp, artifact digest, and review-record reference. DISPUTED and REVOKED records require explicit reasons and timestamps. This schema does not itself prove the issuer or reviewer identity; that requires the future identity/trust service.

## Evidence lifecycle

`CLAIMED -> OBSERVED -> VERIFIED`

Alternative states:
- `DISPUTED`: evidence or its interpretation is challenged.
- `EXPIRED`: evidence has passed its validity period.
- `REVOKED`: an authorized authority withdrew the evidence with a reason.

Do not automatically promote CLAIMED or OBSERVED evidence to VERIFIED. Do not erase disputed or revoked records; preserve their provenance and current status. A new review may create a superseding evidence record.

## Anti-fabrication and independence rules

1. Do not invent human staff, credentials, certifications, work history, or agent competence.
2. Do not treat an agent's own self-assessment as independent evidence.
3. A worker must not verify its own task result or capability evidence.
4. Bind verification to the exact artifact digest and relevant source commit.
5. Record the reviewer, review time, scope, and evidence references.
6. Keep identity attribution separate from competence assessment.
7. Keep competence evidence separate from runtime permissions and security authorization.
8. Record uncertainty and evidence gaps instead of assigning an unsupported score.
9. Expired or revoked evidence must not be used for new scheduling decisions.
10. A capability claim should only influence assignment within the scope actually verified.

## Example and implementation status

This repository currently provides a skill-manifest schema and example skill descriptions. The capability-evidence schema is a new interface specification; a validating CLI, evidence store, cryptographic issuer/reviewer identity service, and Hive scheduling integration are not yet implemented.

The example file is intentionally synthetic and must never be presented as a real worker's qualification.
