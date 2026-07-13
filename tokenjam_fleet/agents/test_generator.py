"""test-generator — Engineering dept — CLEAN BASELINE.

Writes a single unit test for a small function: cheap model, short prompt, short
answer. A healthy baseline with nothing to optimize — it sits alongside the
engineering problem agents (code-reviewer's subagent pattern) as a contrast.

Run:  python -m tokenjam_fleet.agents.test_generator
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import FUNCTION_UNDER_TEST

SERVICE_NAME = "test-generator"
DEPARTMENT = "engineering"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose


def build_prompts() -> list[str]:
    """Return the prompts this agent would send (no API call)."""
    return [
        "Write one concise pytest unit test for this function. Return only the "
        f"test code:\n\n{FUNCTION_UNDER_TEST}"
    ]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()
    for prompt in build_prompts():
        resp = client.messages.create(
            model=MODEL,
            max_tokens=180,
            messages=[{"role": "user", "content": prompt}],
        )
        print(resp.content[0].text if resp.content else "")


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
