"""resume-screener — HR dept — CLEAN BASELINE.

Scores a resume snippet against a role in one line: cheap model, short prompt,
short answer. A healthy baseline in the (new) HR department. All content is
fictional — no real candidate data.

Run:  python -m tokenjam_fleet.agents.resume_screener
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import RESUME_ROLE, RESUME_SNIPPET

SERVICE_NAME = "resume-screener"
DEPARTMENT = "hr"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose


def build_prompts() -> list[str]:
    """Return the prompts this agent would send (no API call)."""
    return [
        f"Score this candidate for the role '{RESUME_ROLE}' on a 1-5 scale and "
        f"give a one-line rationale:\n\n{RESUME_SNIPPET}"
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
