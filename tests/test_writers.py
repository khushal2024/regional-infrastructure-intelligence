import csv
import json
from pathlib import Path

from app.writers import CSVWriter, JSONWriter


def test_json_writer_writes_records(tmp_path: Path):
    path = tmp_path / "output.json"

    records = [
        {
            "record_id": "INF-001",
            "name": "Peshawar Substation",
            "voltage": 132,
        }
    ]

    JSONWriter().write(records, path)

    assert path.exists()

    data = json.loads(
        path.read_text(encoding="utf-8")
    )

    assert data == records


def test_csv_writer_writes_records(tmp_path: Path):
    path = tmp_path / "output.csv"

    records = [
        {
            "record_id": "INF-001",
            "name": "Peshawar Substation",
            "voltage": 132,
        }
    ]

    CSVWriter().write(records, path)

    assert path.exists()

    with path.open(
        "r",
        encoding="utf-8",
        newline="",
    ) as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["record_id"] == "INF-001"
    assert rows[0]["name"] == "Peshawar Substation"
    assert rows[0]["voltage"] == "132"


def test_json_writer_creates_parent_directory(
    tmp_path: Path,
):
    path = tmp_path / "nested" / "output.json"

    JSONWriter().write(
        [{"record_id": "INF-001"}],
        path,
    )

    assert path.exists()