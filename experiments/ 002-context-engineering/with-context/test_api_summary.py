"""Tests for the API request summary utility."""

import json
import tempfile
import unittest
from pathlib import Path

from api_summary import main, read_records, summarize_records


class SummarizeRecordsTests(unittest.TestCase):
    def test_normal_input(self) -> None:
        records = [
            {"endpoint": "/users", "status_code": 200, "latency_ms": 20},
            {"endpoint": "/orders", "status_code": 503, "latency_ms": 40},
        ]
        self.assertEqual(
            summarize_records(records),
            {"total_requests": 2, "failed_requests": 1, "average_latency_ms": 30.0},
        )

    def test_empty_input(self) -> None:
        self.assertEqual(
            summarize_records([]),
            {"total_requests": 0, "failed_requests": 0, "average_latency_ms": 0.0},
        )

    def test_invalid_record_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "latency_ms"):
            summarize_records([{"endpoint": "/", "status_code": 200, "latency_ms": -1}])
        with self.assertRaisesRegex(ValueError, "status_code"):
            summarize_records([{"endpoint": "/", "status_code": "200", "latency_ms": 1}])

    def test_non_array_input_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "array"):
            summarize_records({})


class CommandLineTests(unittest.TestCase):
    def test_malformed_json_returns_nonzero_without_traceback(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text("{bad", encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                read_records(path)
            # The CLI converts malformed JSON into a concise error and exit status.
            from contextlib import redirect_stderr
            from io import StringIO

            stderr = StringIO()
            with redirect_stderr(stderr):
                result = main([str(path)])
            self.assertEqual(result, 1)
            self.assertIn("error:", stderr.getvalue())
            self.assertNotIn("Traceback", stderr.getvalue())

    def test_missing_file_returns_nonzero(self) -> None:
        from contextlib import redirect_stderr
        from io import StringIO

        stderr = StringIO()
        with redirect_stderr(stderr):
            result = main(["/definitely/not/a/request-file.json"])
        self.assertEqual(result, 1)
        self.assertIn("error:", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
