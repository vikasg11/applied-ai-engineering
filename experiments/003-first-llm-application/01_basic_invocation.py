
import os
import time

from ollama import Client

MODEL = os.getenv("OLLAMA_MODEL", "qwen3:8b")
HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")


def main() -> None:
    client = Client(host=HOST, timeout=120.0)

    start = time.perf_counter()

    response = client.chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a senior software architect. "
                    "Provide concise and accurate answers."
                ),
            },
            {
                "role": "user",
                "content": (
                    "Explain the difference between "
                    "a monolith and microservices "
                    "in three sentences."
                ),
            },
        ],
        stream=False,
        think=False,
        options={
            "temperature": 0.2,
            "num_ctx": 4096,
            "num_predict": 256,
        },
    )

    elapsed = time.perf_counter() - start

    print("\n--- MODEL RESPONSE ---")
    print(response.message.content)

    print("\n--- INFERENCE METRICS ---")
    print(f"Model: {response.model}")
    print(f"Client latency: {elapsed:.2f}s")
    print(f"Input tokens: {response.prompt_eval_count}")
    print(f"Output tokens: {response.eval_count}")

    if response.load_duration is not None:
        print(
            f"Model loading: "
            f"{response.load_duration / 1e9:.3f}s"
        )

    if response.eval_duration and response.eval_count:
        throughput = (
            response.eval_count
            / (response.eval_duration / 1e9)
        )

        print(f"Throughput: {throughput:.2f} tokens/s")


if __name__ == "__main__":
    main()
