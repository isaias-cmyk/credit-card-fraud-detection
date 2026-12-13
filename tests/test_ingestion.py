import pandas as pd
import pytest

from fraud_detection.ingestion import DataIngestion


def test_load_valid_csv(tmp_path):
    file_path = tmp_path / "transactions.csv"

    file_path.write_text(
        "Amount,Class\n100.50,0\n250.00,1\n",
        encoding="utf-8",
    )

    ingestion = DataIngestion(file_path)
    dataframe = ingestion.load()

    assert isinstance(dataframe, pd.DataFrame)
    assert dataframe.shape == (2, 2)
    assert list(dataframe.columns) == ["Amount", "Class"]
    assert dataframe["Class"].tolist() == [0, 1]


def test_load_missing_file(tmp_path):
    file_path = tmp_path / "missing.csv"

    ingestion = DataIngestion(file_path)

    with pytest.raises(FileNotFoundError):
        ingestion.load()


def test_load_empty_file(tmp_path):
    file_path = tmp_path / "empty.csv"

    file_path.touch()

    ingestion = DataIngestion(file_path)

    with pytest.raises(pd.errors.EmptyDataError):
        ingestion.load()
