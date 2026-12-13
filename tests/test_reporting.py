import json

import pytest

from fraud_detection.reporting import QualityReport
from fraud_detection.validation import ValidationResult


def create_result(
    rule_id="DQ01",
    passed=True,
    severity="CRITICAL",
):
    return ValidationResult(
        rule_id=rule_id,
        description="Test rule",
        passed=passed,
        severity=severity,
        details="Test details",
    )


def test_validation_result_to_dict():
    result = create_result()
    data = result.to_dict()

    assert data["rule_id"] == "DQ01"
    assert data["passed"] is True
    assert data["severity"] == "CRITICAL"


def test_report_passed():
    results = [
        create_result(),
        create_result(rule_id="DQ02"),
    ]

    summary = QualityReport(results).summary()

    assert summary["status"] == "PASSED"
    assert summary["total_rules"] == 2
    assert summary["passed"] == 2
    assert summary["failed"] == 0
    assert summary["critical_failures"] == 0
    assert summary["warnings"] == 0


def test_report_passed_with_warnings():
    results = [
        create_result(),
        create_result(
            rule_id="DQ08",
            passed=False,
            severity="WARNING",
        ),
    ]

    summary = QualityReport(results).summary()

    assert summary["status"] == "PASSED_WITH_WARNINGS"
    assert summary["passed"] == 1
    assert summary["failed"] == 1
    assert summary["warnings"] == 1
    assert summary["critical_failures"] == 0


def test_report_failed():
    results = [
        create_result(passed=False),
    ]

    summary = QualityReport(results).summary()

    assert summary["status"] == "FAILED"
    assert summary["critical_failures"] == 1
    assert summary["failed"] == 1


def test_report_empty_results():
    summary = QualityReport([]).summary()

    assert summary["status"] == "FAILED"
    assert summary["total_rules"] == 0


def test_save_json_report(tmp_path):
    destination = tmp_path / "reports" / "quality.json"

    report = QualityReport([create_result()])
    result = report.save(destination)

    assert result == destination
    assert destination.is_file()

    content = json.loads(destination.read_text(encoding="utf-8"))

    assert content["status"] == "PASSED"
    assert content["total_rules"] == 1
    assert "generated_at" in content
    assert len(content["rules"]) == 1


def test_existing_report_is_preserved(tmp_path):
    destination = tmp_path / "quality.json"

    destination.write_text(
        "original report",
        encoding="utf-8",
    )

    report = QualityReport([create_result()])

    with pytest.raises(FileExistsError):
        report.save(destination)

    assert destination.read_text(encoding="utf-8") == "original report"
