import json
from pathlib import Path

import pytest

from app.processing.pipeline import ProcessingPipeline


def test_pipeline_processes_json_file(tmp_path: Path):
    input_path = tmp_path / "input.json"
    output_path = tmp_path / "output.json"

    source = [
        {
            "record_id": "INF-100",
            "name": "  Peshawar    Substation ",
            "operator": " wapda ",
            "category": "sub-station",
            "voltage": "132000 V",
            "capacity": "50000 kW",
        }
    ]

    input_path.write_text(
        json.dumps(source),
        encoding="utf-8",
    )

    pipeline = ProcessingPipeline()

    results = pipeline.run(
        input_path,
        output_path,
    )

    assert len(results) == 1

    assert (
        results[0].normalized["name"]
        == "Peshawar Substation"
    )

    assert (
        results[0].normalized["operator"]
        == "WAPDA"
    )

    assert (
        results[0].normalized["voltage"]
        == 132
    )

    assert output_path.exists()

    output = json.loads(
        output_path.read_text(
            encoding="utf-8"
        )
    )

    assert len(output) == 1

    assert (
        output[0]["normalized"]["voltage"]
        == 132
    )


def test_pipeline_processes_csv_file(tmp_path: Path):
    input_path = tmp_path / "input.csv"
    output_path = tmp_path / "output.json"

    input_path.write_text(
        "record_id,name,operator,category,voltage,capacity\n"
        "INF-101,Peshawar Substation,WAPDA,substation,132000 V,50 MW\n",
        encoding="utf-8",
    )

    pipeline = ProcessingPipeline()

    results = pipeline.run(
        input_path,
        output_path,
    )

    assert len(results) == 1

    assert (
        results[0].normalized["voltage"]
        == 132
    )

    assert (
        results[0].normalized["capacity"]
        == 50
    )

    assert output_path.exists()


def test_pipeline_writes_csv(tmp_path: Path):
    input_path = tmp_path / "input.json"
    output_path = tmp_path / "output.csv"

    source = [
        {
            "record_id": "INF-102",
            "name": "Peshawar Substation",
            "operator": "WAPDA",
            "category": "substation",
            "voltage": "132 kV",
            "capacity": "50 MW",
        }
    ]

    input_path.write_text(
        json.dumps(source),
        encoding="utf-8",
    )

    pipeline = ProcessingPipeline()

    pipeline.run(
        input_path,
        output_path,
    )

    assert output_path.exists()

    content = output_path.read_text(
        encoding="utf-8"
    )

    assert "record_id" in content
    assert "INF-102" in content


def test_pipeline_rejects_unknown_input_format(
    tmp_path: Path,
):
    input_path = tmp_path / "input.txt"

    input_path.write_text(
        "test",
        encoding="utf-8",
    )

    pipeline = ProcessingPipeline()

    with pytest.raises(ValueError):
        pipeline.read(input_path)


def test_pipeline_rejects_unknown_output_format(
    tmp_path: Path,
):
    pipeline = ProcessingPipeline()

    with pytest.raises(ValueError):
        pipeline.write([], tmp_path / "output.txt")