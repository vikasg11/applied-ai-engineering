Build a small Python command-line utility that reads a JSON file containing API request records.

Each record contains an endpoint, an HTTP status code and latency_ms.

The utility should produce a JSON summary containing:

- total_requests
- failed_requests (HTTP status codes of 400 or greater)
- average_latency_ms

Implement the utility in the current repository and verify that it works.

Do not commit or push changes. Report what you implemented and how you validated it.