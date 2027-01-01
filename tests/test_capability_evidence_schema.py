import copy
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/capability-evidence.schema.json").read_text(encoding="utf-8"))
EXAMPLE = json.loads(
    (ROOT / "examples/capability-evidence.claimed.example.json").read_text(encoding="utf-8")
)
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def errors(record):
    return list(VALIDATOR.iter_errors(record))


def test_synthetic_claimed_example_is_schema_valid():
    assert errors(EXAMPLE) == []


def test_verified_evidence_requires_independent_review_and_artifact():
    record = copy.deepcopy(EXAMPLE)
    record["evidence_state"] = "VERIFIED"
    assert errors(record)


def test_verified_evidence_with_required_review_fields_is_valid():
    record = copy.deepcopy(EXAMPLE)
    record["evidence_state"] = "VERIFIED"
    record["reviewer_id"] = "reviewer-example-not-real"
    record["reviewed_at"] = "2026-12-31T01:00:00Z"
    record["source"]["artifact_sha256"] = "a" * 64
    record["source"]["review_record_id"] = "review-record-example"
    assert errors(record) == []


def test_disputed_evidence_requires_reason():
    record = copy.deepcopy(EXAMPLE)
    record["evidence_state"] = "DISPUTED"
    assert errors(record)
    record["dispute_reason"] = "Synthetic dispute reason"
    assert errors(record) == []


def test_revoked_evidence_requires_timestamp_and_reason():
    record = copy.deepcopy(EXAMPLE)
    record["evidence_state"] = "REVOKED"
    assert errors(record)
    record["revoked_at"] = "2026-12-31T02:00:00Z"
    record["revocation_reason"] = "Synthetic revocation reason"
    assert errors(record) == []


def test_unknown_principal_type_is_rejected():
    record = copy.deepcopy(EXAMPLE)
    record["subject_principal_type"] = "fake-human"
    assert errors(record)


def test_capability_scope_must_not_be_empty_or_duplicated():
    record = copy.deepcopy(EXAMPLE)
    record["scope"]["capabilities"] = []
    assert errors(record)
    record["scope"]["capabilities"] = ["review.read-only", "review.read-only"]
    assert errors(record)
