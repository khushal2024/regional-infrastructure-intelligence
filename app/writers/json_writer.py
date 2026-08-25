from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class JSONWriter:
    """Writes processed infrastructure records to JSON."""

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

        with file_path.open(
            "w",
            encoding="utf-8",
        ) as file:
            json.dump(
                records,
                file,
                indent=2,
                ensure_ascii=False,
            )

            file.write("\n")