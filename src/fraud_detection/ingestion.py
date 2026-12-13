from pathlib import Path

import pandas as pd


class DataIngestion:
    """Load transaction data from a local CSV file."""

    def __init__(self, file_path: str | Path) -> None:
        self.file_path = Path(file_path)

    def load(self) -> pd.DataFrame:
        """Read and return transaction data."""

        if not self.file_path.is_file():
            raise FileNotFoundError(f"Dataset not found: {self.file_path}")

        dataframe = pd.read_csv(self.file_path)

        return dataframe
