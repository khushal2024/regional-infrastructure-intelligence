from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class JSONReader:
    """Reads infrastructure records from a JSON file."""

    def read(self, path: str | Path) -> list[dict[str, Any]]:
        file_path = Path(path)

        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError(
                "JSON input must contain a list of records."
            )

        for index, record in enumerate(data):
            if not isinstance(record, dict):
                raise ValueError(
                    f"JSON record at index {index} must be an object."
                )

        return data