from __future__ import annotations

import csv
from pathlib import Path
from typing import Any


class CSVReader:
    """Reads infrastructure records from a CSV file."""

    def read(self, path: str | Path) -> list[dict[str, Any]]:
        file_path = Path(path)

        with file_path.open(
            "r",
            encoding="utf-8-sig",
            newline="",
        ) as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                raise ValueError(
                    "CSV input must contain a header row."
                )

            records: list[dict[str, Any]] = []

            for row in reader:
                records.append(dict(row))

        return records