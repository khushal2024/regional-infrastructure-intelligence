from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

from app.processing.pipeline import ProcessingPipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Regional Infrastructure Intelligence processing pipeline"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Input JSON or CSV file",
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Output JSON or CSV file",
    )

    parser.add_argument(
        "--stats",
        required=False,
        help="Optional statistics JSON output file",
    )

    parser.add_argument(
        "--config",
        default="config",
        help="Configuration directory",
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging",
    )

    return parser


def configure_logging(verbose: bool = False) -> None:
    level = logging.DEBUG if verbose else logging.INFO

    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    configure_logging(args.verbose)

    logger = logging.getLogger(
        "regional_infrastructure_intelligence"
    )

    try:
        input_path = Path(args.input)
        output_path = Path(args.output)

        if not input_path.exists():
            logger.error(
                "Input file does not exist: %s",
                input_path,
            )
            return 1

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        pipeline = ProcessingPipeline(
            config_dir=args.config
        )

        logger.info(
            "Starting processing: %s",
            input_path,
        )

        results = pipeline.run(
            input_path,
            output_path,
        )

        statistics = pipeline.collect_statistics(
            results
        )

        if args.stats:
            stats_path = Path(args.stats)

            stats_path.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            with stats_path.open(
                "w",
                encoding="utf-8",
            ) as file:
                json.dump(
                    statistics.model_dump(mode="json"),
                    file,
                    indent=2,
                    ensure_ascii=False,
                )

            logger.info(
                "Statistics written to: %s",
                stats_path,
            )

        logger.info(
            "Processed %d records",
            statistics.total_records,
        )

        logger.info(
            "Processed output written to: %s",
            output_path,
        )

        logger.info(
            "Processing completed successfully"
        )

        print()
        print("Processing completed successfully")
        print("--------------------------------")
        print(
            f"Input records:       "
            f"{statistics.total_records}"
        )
        print(
            f"Successful records:  "
            f"{statistics.successful_records}"
        )
        print(
            f"Review required:     "
            f"{statistics.records_requiring_review}"
        )
        print(
            f"Transformations:     "
            f"{statistics.total_transformations}"
        )
        print(
            f"Validation issues:   "
            f"{statistics.total_validation_issues}"
        )
        print(
            f"Review rate:         "
            f"{statistics.review_rate:.1%}"
        )
        print(
            f"Success rate:        "
            f"{statistics.success_rate:.1%}"
        )

        if args.stats:
            print(
                f"Statistics:          "
                f"{args.stats}"
            )

        print(
            f"Output:              "
            f"{output_path}"
        )

        return 0

    except Exception as exc:
        logger.exception(
            "Processing failed: %s",
            exc,
        )

        print(
            f"Processing failed: {exc}",
            file=sys.stderr,
        )

        return 1


if __name__ == "__main__":
    raise SystemExit(main())
