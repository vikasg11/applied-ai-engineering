
import argparse
import os
import time
from pathlib import Path

from ollama import Client, ResponseError
from pydantic import ValidationError

from schemas import ReviewResult


MODEL = os.getenv("OLLAMA_MODEL", "qwen3:8b")
HOST = "http://127.0.0.1:11434"

BASE_DIR = Path(__file__).resolve().parent
MAX_DIFF_BYTES = 4000


def review_diff(
    diff: str,
    instructions: str,
) -> ReviewResult:
    client = Client(
        host=HOST,
        timeout=120.0,
    )

    start = time.perf_counter()

    response = client.chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": instructions,
            },
            {
                "role": "user",
                "content": (
                    "Review the following Git diff.\n\n"
                    "<git_diff>\n"
                    f"{diff}\n"
                    "</git_diff>"
                ),
            },
        ],
        format=ReviewResult.model_json_schema(),
        stream=False,
        think=False,
        options={
            "temperature": 0.2,
            "seed": 42,
            "num_ctx": 4096,
            "num_predict": 1024,
        },
    )

    elapsed = time.perf_counter() - start

    print("\n--- INFERENCE METRICS ---")
    print(f"Model: {response.model}")
    print(f"Latency: {elapsed:.3f}s")
    print(f"Input tokens: {response.prompt_eval_count}")
    print(f"Output tokens: {response.eval_count}")
    print(f"Stop reason: {response.done_reason}")

    if response.done_reason == "length":
        raise ValueError(
            "Model response reached the output token limit."
        )

    return ReviewResult.model_validate_json(
        response.message.content
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a structured Git diff review."
    )

    parser.add_argument("diff", type=Path)

    parser.add_argument(
        "--output",
        type=Path,
        help="Optional JSON output file",
    )

    args = parser.parse_args()

    try:
        diff = args.diff.read_text(encoding="utf-8")

        instructions = (
            BASE_DIR / "prompts/review_v3_structured.txt"
        ).read_text(encoding="utf-8")

        if not diff.strip():
            raise ValueError("The diff is empty.")

        if len(diff.encode("utf-8")) > MAX_DIFF_BYTES:
            raise ValueError("The diff exceeds the size limit.")

        result = review_diff(diff, instructions)

        output = result.model_dump_json(indent=2)

        print("\n--- VALIDATED REVIEW ---")
        print(output)

        if args.output:
            args.output.write_text(
                output + "\n",
                encoding="utf-8",
            )

    except (
        OSError,
        ValueError,
        ValidationError,
        ResponseError,
        ConnectionError,
    ) as exc:
        parser.exit(
            status=1,
            message=f"Review failed: {exc}\n",
        )


if __name__ == "__main__":
    main()
