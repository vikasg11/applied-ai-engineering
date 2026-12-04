
import argparse
import os
import time
from pathlib import Path

from ollama import Client

MODEL = os.getenv("OLLAMA_MODEL", "qwen3:8b")
HOST = "http://127.0.0.1:11434"

MAX_DIFF_BYTES = 4000


def build_messages(
    instructions: str,
    diff: str,
) -> list[dict[str, str]]:
    return [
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
    ]


def review_diff(
    diff: str,
    instructions: str,
) -> None:
    client = Client(host=HOST, timeout=120.0)

    messages = build_messages(instructions, diff)

    start = time.perf_counter()

    response = client.chat(
        model=MODEL,
        messages=messages,
        stream=False,
        think=False,
        options={
            "temperature": 0.2,
            "seed": 42,
            "num_ctx": 4096,
            "num_predict": 768,
        },
    )

    elapsed = time.perf_counter() - start

    print("\n--- CODE REVIEW ---")
    print(response.message.content)

    print("\n--- METRICS ---")
    print(f"Model: {response.model}")
    print(f"Latency: {elapsed:.3f}s")
    print(f"Input tokens: {response.prompt_eval_count}")
    print(f"Output tokens: {response.eval_count}")
    print(f"Stop reason: {response.done_reason}")

    if response.eval_duration and response.eval_count:
        throughput = (
            response.eval_count
            / (response.eval_duration / 1e9)
        )
        print(f"Throughput: {throughput:.2f} tokens/s")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Review a Git diff using a local LLM."
    )

    parser.add_argument(
        "diff",
        type=Path,
        help="Path to a Git diff file",
    )

    parser.add_argument(
        "--prompt",
        type=Path,
        default=Path("prompts/review_v2.txt"),
    )

    args = parser.parse_args()

    try:
        diff = args.diff.read_text(encoding="utf-8")
        instructions = args.prompt.read_text(
            encoding="utf-8"
        )
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))

    if not diff.strip():
        parser.error("The diff is empty.")

    if len(diff.encode("utf-8")) > MAX_DIFF_BYTES:
        parser.error("The diff exceeds the input size limit.")

    review_diff(diff, instructions)


if __name__ == "__main__":
    main()
