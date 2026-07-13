"""policy-qa-bot — HR dept — CLEAN BASELINE.

Answers a short HR-policy question in a sentence or two: cheap model, short
prompt, short answer. A healthy baseline in the (new) HR department. The policy
details are fictional — no real employee handbook.

Run:  python -m tokenjam_fleet.agents.policy_qa_bot
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import POLICY_QUESTION

SERVICE_NAME = "policy-qa-bot"
DEPARTMENT = "hr"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose


def build_prompts() -> list[str]:
    """Return the prompts this agent would send (no API call)."""
    return [
        "Answer this HR-policy question for Northwind AI in one or two "
        f"sentences:\n\n{POLICY_QUESTION}"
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
