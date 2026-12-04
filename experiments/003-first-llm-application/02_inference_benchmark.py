
import time

from ollama import Client

MODEL = "qwen3:8b"

client = Client(
    host="http://localhost:11434",
    timeout=120.0,
)


def benchmark(label: str) -> None:
    start = time.perf_counter()

    response = client.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": (
                    "Explain five advantages of "
                    "event-driven architecture. "
                    "Use approximately 100 words."
                ),
            }
        ],
        think=False,
        stream=False,
        keep_alive="5m",
        options={
            "temperature": 0.2,
            "seed": 42,
            "num_ctx": 4096,
            "num_predict": 256,
        },
    )

    elapsed = time.perf_counter() - start

    load_time = (response.load_duration or 0) / 1e9
    generation_time = (response.eval_duration or 0) / 1e9
    output_tokens = response.eval_count or 0

    throughput = (
        output_tokens / generation_time
        if generation_time > 0
        else 0
    )

    print(f"\n--- {label} ---")
    print(f"Latency: {elapsed:.3f}s")
    print(f"Model loading: {load_time:.3f}s")
    print(f"Input tokens: {response.prompt_eval_count}")
    print(f"Output tokens: {output_tokens}")
    print(f"Generation time: {generation_time:.3f}s")
    print(f"Throughput: {throughput:.2f} tokens/s")


def main() -> None:
    benchmark("Run 1")
    benchmark("Run 2")
    benchmark("Run 3")


if __name__ == "__main__":
    main()
