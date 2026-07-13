"""ci-triage-bot — Engineering dept — CLEAN BASELINE.

Reads a CI failure log and returns a one-line probable cause: cheap model, short
prompt, short answer. A healthy, well-behaved agent with nothing to optimize —
one of several clean baselines that make the fleet look like a real company
(mostly fine, a few problem agents).

Run:  python -m tokenjam_fleet.agents.ci_triage_bot
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import CI_FAILURE_LOG

SERVICE_NAME = "ci-triage-bot"
DEPARTMENT = "engineering"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose


def build_prompts() -> list[str]:
    """Return the prompts this agent would send (no API call)."""
    return [
        "Summarize the probable root cause of this CI failure in one line:\n\n"
        f"{CI_FAILURE_LOG}"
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
