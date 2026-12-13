import numpy as np
import pandas as pd
import pytest

from fraud_detection.validation import (
    EXPECTED_COLUMNS,
    DataValidator,
)


@pytest.fixture
def valid_dataframe():
    data = {column: [0.1, 0.2, 0.3] for column in EXPECTED_COLUMNS}

    data["Time"] = [0.0, 1.0, 2.0]
    data["Amount"] = [100.0, 200.0, 300.0]
    data["Class"] = [0, 1, 0]

    return pd.DataFrame(data)


def get_rule(results, rule_id):
    return next(result for result in results if result.rule_id == rule_id)


def test_valid_dataframe(valid_dataframe):
    validator = DataValidator(valid_dataframe)
    results = validator.validate()

    assert len(results) == 10
    assert all(result.passed for result in results)
    assert validator.is_valid(results)


def test_empty_dataframe(valid_dataframe):
    dataframe = valid_dataframe.iloc[0:0]

    results = DataValidator(dataframe).validate()

    assert not get_rule(results, "DQ01").passed
    assert not DataValidator.is_valid(results)


def test_missing_column(valid_dataframe):
    dataframe = valid_dataframe.drop(columns=["Amount"])

    results = DataValidator(dataframe).validate()

    assert not get_rule(results, "DQ02").passed
    assert not DataValidator.is_valid(results)


def test_unexpected_column(valid_dataframe):
    valid_dataframe["Extra"] = 1

    results = DataValidator(valid_dataframe).validate()

    assert not get_rule(results, "DQ02").passed
    assert not DataValidator.is_valid(results)


def test_duplicate_column_names(valid_dataframe):
    dataframe = pd.concat(
        [
            valid_dataframe,
            valid_dataframe[["Amount"]],
        ],
        axis=1,
    )

    results = DataValidator(dataframe).validate()

    assert not get_rule(results, "DQ02").passed
    assert not DataValidator.is_valid(results)


@pytest.mark.parametrize(
    "invalid_values",
    [
        ["invalid", "invalid", "invalid"],
        [True, False, True],
        [1j, 2j, 3j],
    ],
)
def test_invalid_data_types(
    valid_dataframe,
    invalid_values,
):
    valid_dataframe["Amount"] = invalid_values

    results = DataValidator(valid_dataframe).validate()

    assert not get_rule(results, "DQ03").passed
    assert not DataValidator.is_valid(results)


def test_missing_values(valid_dataframe):
    valid_dataframe.loc[0, "Amount"] = np.nan

    results = DataValidator(valid_dataframe).validate()

    assert not get_rule(results, "DQ04").passed
    assert not DataValidator.is_valid(results)


def test_invalid_target_class(valid_dataframe):
    valid_dataframe.loc[0, "Class"] = 2

    results = DataValidator(valid_dataframe).validate()

    assert not get_rule(results, "DQ05").passed
    assert not DataValidator.is_valid(results)


def test_negative_amount(valid_dataframe):
    valid_dataframe.loc[0, "Amount"] = -100.0

    results = DataValidator(valid_dataframe).validate()

    assert not get_rule(results, "DQ06").passed
    assert not DataValidator.is_valid(results)


def test_negative_time(valid_dataframe):
    valid_dataframe.loc[0, "Time"] = -1.0

    results = DataValidator(valid_dataframe).validate()

    assert not get_rule(results, "DQ07").passed
    assert not DataValidator.is_valid(results)


def test_duplicate_rows_generate_warning(valid_dataframe):
    dataframe = pd.concat(
        [
            valid_dataframe,
            valid_dataframe.iloc[[0]],
        ],
        ignore_index=True,
    )

    results = DataValidator(dataframe).validate()

    rule = get_rule(results, "DQ08")

    assert not rule.passed
    assert rule.severity == "WARNING"
    assert DataValidator.is_valid(results)


def test_single_target_class(valid_dataframe):
    valid_dataframe["Class"] = 0

    results = DataValidator(valid_dataframe).validate()

    assert not get_rule(results, "DQ09").passed
    assert not DataValidator.is_valid(results)


def test_infinite_values(valid_dataframe):
    valid_dataframe.loc[0, "Amount"] = np.inf

    results = DataValidator(valid_dataframe).validate()

    assert not get_rule(results, "DQ10").passed
    assert not DataValidator.is_valid(results)


def test_empty_validation_results():
    assert not DataValidator.is_valid([])
