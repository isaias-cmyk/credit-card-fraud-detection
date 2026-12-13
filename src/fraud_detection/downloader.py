import logging
from pathlib import Path
from urllib.request import urlretrieve

logger = logging.getLogger(__name__)


class DataDownloader:
    """Download a dataset without overwriting existing files."""

    def __init__(
        self,
        url: str,
        destination: str | Path,
    ) -> None:
        self.url = url
        self.destination = Path(destination)

    def download(self) -> Path:
        """Download the dataset and return its local path."""

        if self.destination.is_file():
            logger.info(
                "Dataset already exists: %s",
                self.destination,
            )
            return self.destination

        self.destination.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        temporary_file = self.destination.with_suffix(".part")

        if temporary_file.exists():
            raise FileExistsError(f"Temporary file already exists: {temporary_file}")

        logger.info("Downloading dataset from %s", self.url)

        try:
            urlretrieve(self.url, temporary_file)
            temporary_file.rename(self.destination)

        except Exception:
            temporary_file.unlink(missing_ok=True)
            logger.exception("Dataset download failed")
            raise

        logger.info(
            "Download completed: %s",
            self.destination,
        )

        return self.destination
