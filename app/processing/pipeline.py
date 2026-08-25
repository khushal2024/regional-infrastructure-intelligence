from __future__ import annotations

from pathlib import Path
from typing import Any

from app.models.records import NormalizedRecord
from app.normalizers.service import NormalizationService
from app.processing.processor import RecordProcessor
from app.readers import CSVReader, JSONReader
from app.statistics import (
    ProcessingStatistics,
    StatisticsCollector,
)
from app.writers import CSVWriter, JSONWriter


class ProcessingPipeline:
    """
    Coordinates reading, processing, statistics, and writing
    infrastructure records.
    """

    def __init__(
        self,
        config_dir: str = "config",
    ) -> None:
        self.processor = RecordProcessor(
            normalizer=NormalizationService(config_dir)
        )

        self.json_reader = JSONReader()
        self.csv_reader = CSVReader()

        self.json_writer = JSONWriter()
        self.csv_writer = CSVWriter()

        self.statistics_collector = StatisticsCollector()

    def read(
        self,
        input_path: str | Path,
    ) -> list[dict[str, Any]]:
        """
        Read records based on file extension.
        """

        path = Path(input_path)

        suffix = path.suffix.lower()

        if suffix == ".json":
            return self.json_reader.read(path)

        if suffix == ".csv":
            return self.csv_reader.read(path)

        raise ValueError(
            f"Unsupported input format: {suffix}"
        )

    def process(
        self,
        records: list[dict[str, Any]],
    ) -> list[NormalizedRecord]:
        """
        Process every source record.
        """

        results: list[NormalizedRecord] = []

        for record in records:
            result = self.processor.process(record)
            results.append(result)

        return results

    def collect_statistics(
        self,
        results: list[NormalizedRecord],
    ) -> ProcessingStatistics:
        """
        Calculate processing and data-quality statistics
        from processed records.
        """

        return self.statistics_collector.collect(results)

    def write(
        self,
        results: list[NormalizedRecord],
        output_path: str | Path,
    ) -> None:
        """
        Write processed records based on output extension.
        """

        path = Path(output_path)

        records = [
            result.model_dump(mode="json")
            for result in results
        ]

        suffix = path.suffix.lower()

        if suffix == ".json":
            self.json_writer.write(records, path)
            return

        if suffix == ".csv":
            self.csv_writer.write(records, path)
            return

        raise ValueError(
            f"Unsupported output format: {suffix}"
        )

    def run(
        self,
        input_path: str | Path,
        output_path: str | Path,
    ) -> list[NormalizedRecord]:
        """
        Execute the complete processing pipeline.
        """

        records = self.read(input_path)

        results = self.process(records)

        self.write(results, output_path)

        return results