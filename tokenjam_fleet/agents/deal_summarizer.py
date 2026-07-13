"""deal-summarizer — Sales dept — CLEAN BASELINE.

Summarizes a deal's status in two sentences from raw notes: cheap model, short
prompt, short answer. A healthy baseline — a well-behaved sales agent alongside
lead-qualifier's script pattern and email-drafter's reuse pattern.

Run:  python -m tokenjam_fleet.agents.deal_summarizer
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import DEAL_NOTES

SERVICE_NAME = "deal-summarizer"
DEPARTMENT = "sales"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose


def build_prompts() -> list[str]:
    """Return the prompts this agent would send (no API call)."""
    return [
        "Summarize this deal's status in exactly two sentences:\n\n"
        f"{DEAL_NOTES}"
    ]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()
    for prompt in build_prompts():
        resp = client.messages.create(
            model=MODEL,
            max_tokens=80,
            messages=[{"role": "user", "content": prompt}],
        )
        print(resp.content[0].text if resp.content else "")


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
