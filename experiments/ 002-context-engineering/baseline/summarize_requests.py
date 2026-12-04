#!/usr/bin/env python3
"""Summarize API request records stored in a JSON array."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def summarize(records: list[dict[str, Any]]) -> dict[str, int | float]:
    """Return request count, failed request count, and mean latency."""
    total = len(records)
    failed = sum(1 for record in records if record["status_code"] >= 400)
    average_latency = (
        sum(record["latency_ms"] for record in records) / total if total else 0
    )
    return {
        "total_requests": total,
        "failed_requests": failed,
        "average_latency_ms": average_latency,
    }


def load_records(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as source:
        records = json.load(source)
    if not isinstance(records, list):
        raise ValueError("input JSON must be an array of request records")
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise ValueError(f"record {index} must be a JSON object")
        if not isinstance(record.get("endpoint"), str):
            raise ValueError(f"record {index} must contain a string 'endpoint'")
        status = record.get("status_code")
        if isinstance(status, bool) or not isinstance(status, int):
            raise ValueError(f"record {index} must contain an integer 'status_code'")
        latency = record.get("latency_ms")
        if isinstance(latency, bool) or not isinstance(latency, (int, float)):
            raise ValueError(f"record {index} must contain a numeric 'latency_ms'")
    return records


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Summarize API request records from a JSON file."
    )
    parser.add_argument("input", type=Path, help="JSON file containing an array of records")
    args = parser.parse_args()

    try:
        summary = summarize(load_records(args.input))
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
