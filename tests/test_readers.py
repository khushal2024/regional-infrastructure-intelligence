import json
from pathlib import Path

import pytest

from app.readers import CSVReader, JSONReader


def test_json_reader_reads_records(tmp_path: Path):
    path = tmp_path / "input.json"

    data = [
        {
            "record_id": "INF-001",
            "name": "Peshawar Substation",
        },
        {
            "record_id": "INF-002",
            "name": "Charsadda Substation",
        },
    ]

    path.write_text(
        json.dumps(data),
        encoding="utf-8",
    )

    records = JSONReader().read(path)

    assert len(records) == 2
    assert records[0]["record_id"] == "INF-001"


def test_json_reader_rejects_non_list(tmp_path: Path):
    path = tmp_path / "input.json"

    path.write_text(
        json.dumps({"record_id": "INF-001"}),
        encoding="utf-8",
    )

    with pytest.raises(ValueError):
        JSONReader().read(path)


def test_csv_reader_reads_records(tmp_path: Path):
    path = tmp_path / "input.csv"

    path.write_text(
        "record_id,name,voltage\n"
        "INF-001,Peshawar Substation,132000 V\n"
        "INF-002,Charsadda Substation,132 kV\n",
        encoding="utf-8",
    )

    records = CSVReader().read(path)

    assert len(records) == 2
    assert records[0]["record_id"] == "INF-001"
    assert records[0]["voltage"] == "132000 V"


def test_csv_reader_handles_empty_file(tmp_path: Path):
    path = tmp_path / "input.csv"

    path.write_text(
        "",
        encoding="utf-8",
    )

    with pytest.raises(ValueError):
        CSVReader().read(path)