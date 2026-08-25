from __future__ import annotations

import csv
from pathlib import Path
from typing import Any


class CSVWriter:
    """Writes processed infrastructure records to CSV."""

    def write(
        self,
        records: list[dict[str, Any]],
        path: str | Path,
    ) -> None:
        file_path = Path(path)

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        if not records:
            file_path.write_text(
                "",
                encoding="utf-8",
            )
            return

        fieldnames = list(records[0].keys())

        with file_path.open(
            "w",
            encoding="utf-8",
            newline="",
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames,
                extrasaction="ignore",
            )

            writer.writeheader()
            writer.writerows(records)