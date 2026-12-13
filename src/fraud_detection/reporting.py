import json
from datetime import UTC, datetime
from pathlib import Path

from fraud_detection.validation import (
    DataValidator,
    ValidationResult,
)


class QualityReport:
    """Generate data quality reports."""

    def __init__(
        self,
        results: list[ValidationResult],
    ) -> None:
        self.results = results

    def summary(self) -> dict:
        """Return aggregated validation results."""

        passed = sum(result.passed for result in self.results)

        failed = len(self.results) - passed

        critical_failures = sum(
            not result.passed and result.severity == "CRITICAL"
            for result in self.results
        )

        warnings = sum(
            not result.passed and result.severity == "WARNING"
            for result in self.results
        )

        if not DataValidator.is_valid(self.results):
            status = "FAILED"
        elif warnings:
            status = "PASSED_WITH_WARNINGS"
        else:
            status = "PASSED"

        return {
            "generated_at": datetime.now(UTC).isoformat(),
            "status": status,
            "total_rules": len(self.results),
            "passed": passed,
            "failed": failed,
            "critical_failures": critical_failures,
            "warnings": warnings,
            "rules": [result.to_dict() for result in self.results],
        }

    def save(self, destination: str | Path) -> Path:
        """Save a new JSON report without overwriting files."""

        destination = Path(destination)

        destination.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with destination.open(
            "x",
            encoding="utf-8",
        ) as file:
            json.dump(
                self.summary(),
                file,
                indent=4,
                ensure_ascii=False,
            )

        return destination
