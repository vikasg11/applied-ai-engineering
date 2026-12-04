# API request summary

This Python 3.12+ command-line utility reads a JSON array of API request records and prints a JSON summary with `total_requests`, `failed_requests` (status codes at least 400), and `average_latency_ms`.

Each record must be an object with a string `endpoint`, an integer `status_code`, and a finite, non-negative numeric `latency_ms`. An empty array is valid and reports an average latency of `0.0`. The utility assumes the file is UTF-8 JSON and counts all records; it does not check endpoint semantics or constrain status codes to a particular HTTP range.

## Run

```sh
python3 api_summary.py requests.json
```

## Test

```sh
python3 -m unittest -v
```
