"""spec-writer — Product dept — CLEAN BASELINE.

Turns a one-line feature idea into a 3-bullet spec: cheap model, short prompt,
short answer. A healthy baseline — a well-behaved product agent next to
roadmap-assistant's downsize anti-pattern.

Run:  python -m tokenjam_fleet.agents.spec_writer
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import FEATURE_IDEA

SERVICE_NAME = "spec-writer"
DEPARTMENT = "product"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose


def build_prompts() -> list[str]:
    """Return the prompts this agent would send (no API call)."""
    return [
        "Turn this feature idea into a 3-bullet spec (problem, scope, "
        f"success metric):\n\n{FEATURE_IDEA}"
    ]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()
    for prompt in build_prompts():
        resp = client.messages.create(
            model=MODEL,
            max_tokens=120,
            messages=[{"role": "user", "content": prompt}],
        )
        print(resp.content[0].text if resp.content else "")


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
