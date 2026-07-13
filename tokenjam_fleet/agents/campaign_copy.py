"""campaign-copy — Marketing dept — CLEAN BASELINE.

Drafts a single short ad headline from a product brief: cheap model, short
prompt, short answer. A healthy baseline — a well-behaved marketing agent next to
seo-analyzer's verbose anti-pattern.

Run:  python -m tokenjam_fleet.agents.campaign_copy
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import CAMPAIGN_BRIEF

SERVICE_NAME = "campaign-copy"
DEPARTMENT = "marketing"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose


def build_prompts() -> list[str]:
    """Return the prompts this agent would send (no API call)."""
    return [
        "Write one punchy ad headline (max 12 words) for this feature:\n\n"
        f"{CAMPAIGN_BRIEF}"
    ]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()
    for prompt in build_prompts():
        resp = client.messages.create(
            model=MODEL,
            max_tokens=40,
            messages=[{"role": "user", "content": prompt}],
        )
        print(resp.content[0].text if resp.content else "")


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
