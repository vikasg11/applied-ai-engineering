"""Summarize API request records from a JSON file."""

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any, Sequence


def summarize_records(records: Any) -> dict[str, int | float]:
    """Validate request records and return aggregate request metrics."""
    if not isinstance(records, list):
        raise ValueError("input JSON must be an array of request records")

    failed_requests = 0
    total_latency = 0.0
    for index, record in enumerate(records):
        prefix = f"record {index}"
        if not isinstance(record, dict):
            raise ValueError(f"{prefix} must be a JSON object")
        if "endpoint" not in record or not isinstance(record["endpoint"], str):
            raise ValueError(f"{prefix} must contain a string 'endpoint'")
        status = record.get("status_code")
        if isinstance(status, bool) or not isinstance(status, int):
            raise ValueError(f"{prefix} must contain an integer 'status_code'")
        latency = record.get("latency_ms")
        if isinstance(latency, bool) or not isinstance(latency, (int, float)):
            raise ValueError(f"{prefix} must contain a numeric 'latency_ms'")
        if not math.isfinite(latency):
            raise ValueError(f"{prefix} 'latency_ms' must be finite")
        if latency < 0:
            raise ValueError(f"{prefix} 'latency_ms' cannot be negative")

        failed_requests += status >= 400
        total_latency += latency

    count = len(records)
    return {
        "total_requests": count,
        "failed_requests": failed_requests,
        "average_latency_ms": total_latency / count if count else 0.0,
    }


def read_records(path: Path) -> Any:
    """Read JSON data from the requested file."""
    with path.open("r", encoding="utf-8") as input_file:
        return json.load(input_file)


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line interface."""
    parser = argparse.ArgumentParser(description="Summarize API request records from JSON.")
    parser.add_argument("input", type=Path, help="path to a JSON array of request records")
    args = parser.parse_args(argv)

    try:
        summary = summarize_records(read_records(args.input))
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(json.dumps(summary, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
