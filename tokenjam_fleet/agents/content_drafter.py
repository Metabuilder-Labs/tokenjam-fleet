"""content-drafter — Marketing dept — CLEAN BASELINE.

Single-shot Anthropic Haiku call: drafts a short blog intro from a topic. This is
a healthy baseline with nothing to optimize — a cheap model, a short prompt, a
short answer — so you can see a well-behaved agent alongside the ones that
deliberately trip an analyzer.

Run:  python -m tokenjam_fleet.agents.content_drafter
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import BLOG_TOPICS

SERVICE_NAME = "content-drafter"
DEPARTMENT = "marketing"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose


def build_prompts() -> list[str]:
    """Return the prompts this agent would send (no API call)."""
    return [
        f"Write a punchy 120-word blog intro for Northwind AI on: {BLOG_TOPICS[0]}"
    ]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    # Import after init_telemetry so OpenLLMetry has patched the SDK first.
    from anthropic import Anthropic

    client = Anthropic()
    for prompt in build_prompts():
        resp = client.messages.create(
            model=MODEL,
            max_tokens=200,
            messages=[{"role": "user", "content": prompt}],
        )
        print(resp.content[0].text if resp.content else "")


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
