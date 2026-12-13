from unittest.mock import patch

import pytest

from fraud_detection.downloader import DataDownloader

DATASET_URL = "https://example.com/creditcard.csv"


def test_download_new_file(tmp_path):
    destination = tmp_path / "raw" / "creditcard.csv"

    def fake_download(url, filename):
        filename.write_text(
            "Amount,Class\n100,0\n200,1\n",
            encoding="utf-8",
        )

    with patch(
        "fraud_detection.downloader.urlretrieve",
        side_effect=fake_download,
    ) as mocked_download:
        downloader = DataDownloader(DATASET_URL, destination)
        result = downloader.download()

    assert result == destination
    assert destination.is_file()
    assert not destination.with_suffix(".part").exists()
    mocked_download.assert_called_once()


def test_existing_file_is_preserved(tmp_path):
    destination = tmp_path / "creditcard.csv"
    destination.write_text("original content", encoding="utf-8")

    with patch("fraud_detection.downloader.urlretrieve") as mocked_download:
        downloader = DataDownloader(DATASET_URL, destination)
        result = downloader.download()

    assert result == destination
    assert destination.read_text(encoding="utf-8") == "original content"

    mocked_download.assert_not_called()


def test_download_failure(tmp_path):
    destination = tmp_path / "creditcard.csv"

    def failed_download(url, filename):
        filename.write_text("partial download", encoding="utf-8")
        raise OSError("Network failure")

    with patch(
        "fraud_detection.downloader.urlretrieve",
        side_effect=failed_download,
    ):
        downloader = DataDownloader(DATASET_URL, destination)

        with pytest.raises(OSError, match="Network failure"):
            downloader.download()

    assert not destination.exists()
    assert not destination.with_suffix(".part").exists()


def test_existing_temporary_file_is_preserved(tmp_path):
    destination = tmp_path / "creditcard.csv"
    temporary_file = destination.with_suffix(".part")

    temporary_file.write_text(
        "existing temporary content",
        encoding="utf-8",
    )

    downloader = DataDownloader(DATASET_URL, destination)

    with pytest.raises(FileExistsError):
        downloader.download()

    assert temporary_file.read_text(encoding="utf-8") == "existing temporary content"

    assert not destination.exists()
