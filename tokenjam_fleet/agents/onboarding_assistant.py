"""onboarding-assistant — HR dept — CLEAN BASELINE.

Produces a single new-hire day-1 checklist item for a role: cheap model, short
prompt, short answer. A healthy baseline in the (new) HR department. All content
is fictional.

Run:  python -m tokenjam_fleet.agents.onboarding_assistant
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import NEW_HIRE_ROLE

SERVICE_NAME = "onboarding-assistant"
DEPARTMENT = "hr"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose


def build_prompts() -> list[str]:
    """Return the prompts this agent would send (no API call)."""
    return [
        "Write one concrete day-1 onboarding checklist item for a new "
        f"{NEW_HIRE_ROLE} at Northwind AI."
    ]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()
    for prompt in build_prompts():
        resp = client.messages.create(
            model=MODEL,
            max_tokens=60,
            messages=[{"role": "user", "content": prompt}],
        )
        print(resp.content[0].text if resp.content else "")


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
