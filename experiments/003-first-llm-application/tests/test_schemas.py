
import pytest
from pydantic import ValidationError

from schemas import Finding, ReviewResult


@pytest.fixture
def valid_finding() -> dict[str, str]:
    return {
        "severity": "HIGH",
        "category": "SECURITY",
        "file": "users.py",
        "description": "SQL injection",
        "evidence": "Interpolated SQL query",
        "recommendation": "Use parameterised queries.",
    }


def test_valid_finding(valid_finding):
    finding = Finding.model_validate(valid_finding)

    assert finding.severity == "HIGH"


def test_invalid_severity(valid_finding):
    valid_finding["severity"] = "CRITICAL"

    with pytest.raises(ValidationError):
        Finding.model_validate(valid_finding)


def test_missing_required_field(valid_finding):
    del valid_finding["evidence"]

    with pytest.raises(ValidationError):
        Finding.model_validate(valid_finding)


def test_unexpected_field(valid_finding):
    valid_finding["unexpected"] = "value"

    with pytest.raises(ValidationError):
        Finding.model_validate(valid_finding)


def test_empty_findings_allowed():
    result = ReviewResult(
        summary="No defects identified.",
        findings=[],
    )

    assert len(result.findings) == 0


def test_excessive_findings(valid_finding):
    with pytest.raises(ValidationError):
        ReviewResult(
            summary="Too many findings.",
            findings=[valid_finding] * 11,
        )


def test_invalid_json():
    with pytest.raises(ValidationError):
        ReviewResult.model_validate_json(
            "This is not JSON"
        )


def test_json_round_trip(valid_finding):
    result = ReviewResult(
        summary="One defect identified.",
        findings=[Finding.model_validate(valid_finding)],
    )

    restored = ReviewResult.model_validate_json(
        result.model_dump_json()
    )

    assert restored == result
