"""content_writer — Content dept — BASELINE.

Single-shot Anthropic Haiku call: writes a short blog post from a topic. This is
the simplest agent in the fleet — a clean baseline with nothing to optimize, so
you can see a "healthy" agent alongside the ones that trip analyzers.

Run:  python -m tokenjam_fleet.agents.content_writer
"""
from dotenv import load_dotenv

from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import BLOG_TOPICS

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose


def main() -> None:
    load_dotenv()
    init_telemetry("content_writer")

    # Import after init_telemetry so OpenLLMetry has patched the SDK first.
    from anthropic import Anthropic

    client = Anthropic()
    topic = BLOG_TOPICS[0]

    resp = client.messages.create(
        model=MODEL,
        max_tokens=300,
        messages=[
            {
                "role": "user",
                "content": (
                    "Write a punchy 120-word blog intro for Acme Robotics on "
                    f"this topic: {topic}"
                ),
            }
        ],
    )
    print(resp.content[0].text)


if __name__ == "__main__":
    main()
