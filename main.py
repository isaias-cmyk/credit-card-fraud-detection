import logging
from datetime import UTC, datetime
from pathlib import Path

from fraud_detection.downloader import DataDownloader
from fraud_detection.ingestion import DataIngestion
from fraud_detection.reporting import QualityReport
from fraud_detection.validation import DataValidator

DATASET_URL = (
    "https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv"
)

PROJECT_ROOT = Path(__file__).resolve().parent

DATASET_PATH = PROJECT_ROOT / "data" / "raw" / "creditcard.csv"

REPORTS_PATH = PROJECT_ROOT / "reports"


def main() -> None:
    """Execute the data ingestion and validation pipeline."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    # Step 1: Download
    downloader = DataDownloader(
        url=DATASET_URL,
        destination=DATASET_PATH,
    )

    dataset_path = downloader.download()

    # Step 2: Ingestion
    ingestion = DataIngestion(dataset_path)
    dataframe = ingestion.load()

    # Step 3: Initial inspection
    print("\n" + "=" * 60)
    print("CREDIT CARD FRAUD DETECTION")
    print("=" * 60)

    print(f"\nDataset path: {dataset_path}")
    print(f"Total rows: {len(dataframe):,}")
    print(f"Total columns: {len(dataframe.columns)}")

    print("\nColumn names:")
    print(dataframe.columns.tolist())

    print("\nFirst five rows:")
    print(dataframe.head())

    print("\nData types:")
    print(dataframe.dtypes)

    print("\nMissing values:")
    print(dataframe.isna().sum())

    print("\nDuplicate rows:")
    print(dataframe.duplicated().sum())

    # Step 4: Data quality
    validator = DataValidator(dataframe)
    results = validator.validate()

    print("\n" + "=" * 60)
    print("DATA QUALITY VALIDATION")
    print("=" * 60)

    for result in results:
        if result.passed:
            status = "PASS"
        elif result.severity == "WARNING":
            status = "WARN"
        else:
            status = "FAIL"

        print(f"[{status}] {result.rule_id} - {result.description}")

        print(f"       {result.details}")

    # Step 5: Quality report
    report = QualityReport(results)
    summary = report.summary()

    timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%S%fZ")

    report_path = REPORTS_PATH / f"data_quality_{timestamp}.json"

    report.save(report_path)

    print("\n" + "=" * 60)
    print("DATA QUALITY SUMMARY")
    print("=" * 60)

    print(f"Status: {summary['status']}")
    print(f"Total rules: {summary['total_rules']}")
    print(f"Passed: {summary['passed']}")
    print(f"Failed: {summary['failed']}")
    print(f"Critical failures: {summary['critical_failures']}")
    print(f"Warnings: {summary['warnings']}")
    print(f"Report: {report_path}")

    if not validator.is_valid(results):
        raise SystemExit("Pipeline stopped: critical data quality failures.")

    # Step 6: Class distribution
    print("\nClass distribution:")
    print(dataframe["Class"].value_counts())

    print("\nClass distribution (%):")
    print(dataframe["Class"].value_counts(normalize=True) * 100)

    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    main()
