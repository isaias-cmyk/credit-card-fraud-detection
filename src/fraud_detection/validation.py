from dataclasses import asdict, dataclass

import numpy as np
import pandas as pd
from pandas.api.types import (
    is_bool_dtype,
    is_complex_dtype,
    is_numeric_dtype,
)

EXPECTED_COLUMNS = [
    "Time",
    *[f"V{i}" for i in range(1, 29)],
    "Amount",
    "Class",
]


@dataclass
class ValidationResult:
    """Represent the result of a data quality rule."""

    rule_id: str
    description: str
    passed: bool
    severity: str
    details: str

    def to_dict(self) -> dict:
        """Convert the result to a dictionary."""
        return asdict(self)


class DataValidator:
    """Validate the quality of credit card transaction data."""

    def __init__(self, dataframe: pd.DataFrame) -> None:
        self.dataframe = dataframe

    def validate(self) -> list[ValidationResult]:
        """Execute all data quality rules."""

        df = self.dataframe

        results = []

        # DQ01 - Non-empty dataset
        results.append(
            ValidationResult(
                rule_id="DQ01",
                description="Dataset is not empty",
                passed=not df.empty,
                severity="CRITICAL",
                details=f"Total rows: {len(df)}",
            )
        )

        # DQ02 - Expected columns
        missing = sorted(set(EXPECTED_COLUMNS) - set(df.columns))

        unexpected = sorted(
            set(df.columns) - set(EXPECTED_COLUMNS),
            key=str,
        )

        schema_valid = not missing and not unexpected and df.columns.is_unique

        results.append(
            ValidationResult(
                rule_id="DQ02",
                description="Expected schema",
                passed=schema_valid,
                severity="CRITICAL",
                details=(
                    f"Missing: {missing}; "
                    f"Unexpected: {unexpected}; "
                    f"Unique columns: {df.columns.is_unique}"
                ),
            )
        )

        if not schema_valid:
            return results

        # DQ03 - Real numeric columns
        invalid_types = [
            column
            for column in df.columns
            if not is_numeric_dtype(df[column])
            or is_bool_dtype(df[column])
            or is_complex_dtype(df[column])
        ]

        results.append(
            ValidationResult(
                rule_id="DQ03",
                description="Real numeric data types",
                passed=not invalid_types,
                severity="CRITICAL",
                details=f"Invalid columns: {invalid_types}",
            )
        )

        if invalid_types:
            return results

        # DQ04 - Missing values
        null_count = int(df.isna().sum().sum())

        results.append(
            ValidationResult(
                rule_id="DQ04",
                description="No missing values",
                passed=null_count == 0,
                severity="CRITICAL",
                details=f"Missing values: {null_count}",
            )
        )

        # DQ05 - Target values
        invalid_classes = int((~df["Class"].isin([0, 1])).sum())

        results.append(
            ValidationResult(
                rule_id="DQ05",
                description="Valid target classes",
                passed=invalid_classes == 0,
                severity="CRITICAL",
                details=f"Invalid classes: {invalid_classes}",
            )
        )

        # DQ06 - Transaction amount
        negative_amount = int((df["Amount"] < 0).sum())

        results.append(
            ValidationResult(
                rule_id="DQ06",
                description="Non-negative transaction amount",
                passed=negative_amount == 0,
                severity="CRITICAL",
                details=f"Negative amounts: {negative_amount}",
            )
        )

        # DQ07 - Transaction time
        negative_time = int((df["Time"] < 0).sum())

        results.append(
            ValidationResult(
                rule_id="DQ07",
                description="Non-negative transaction time",
                passed=negative_time == 0,
                severity="CRITICAL",
                details=f"Negative time values: {negative_time}",
            )
        )

        # DQ08 - Duplicate records
        duplicates = int(df.duplicated().sum())

        results.append(
            ValidationResult(
                rule_id="DQ08",
                description="No duplicate records",
                passed=duplicates == 0,
                severity="WARNING",
                details=f"Duplicate rows: {duplicates}",
            )
        )

        # DQ09 - Both classes are present
        classes = set(df["Class"].dropna().unique())
        observed_classes = [float(value) for value in sorted(classes)]

        results.append(
            ValidationResult(
                rule_id="DQ09",
                description="Both target classes are present",
                passed=classes == {0, 1},
                severity="CRITICAL",
                details=f"Observed classes: {observed_classes}",
            )
        )

        # DQ10 - Infinite values
        numeric_values = df.to_numpy(
            dtype=float,
            na_value=np.nan,
        )

        infinite_count = int(np.isinf(numeric_values).sum())

        results.append(
            ValidationResult(
                rule_id="DQ10",
                description="No infinite values",
                passed=infinite_count == 0,
                severity="CRITICAL",
                details=f"Infinite values: {infinite_count}",
            )
        )

        return results

    @staticmethod
    def is_valid(results: list[ValidationResult]) -> bool:
        """Return True when all critical rules have passed."""

        return bool(results) and all(
            result.passed for result in results if result.severity == "CRITICAL"
        )
