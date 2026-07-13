"""pr-summarizer — Engineering dept — CLEAN BASELINE.

Summarizes a couple of pull-request descriptions in one short call each: cheap
model, short prompt, short answer. A second healthy baseline (alongside
``content-drafter``) so the fleet isn't all anti-patterns — you can see what a
well-behaved agent looks like next to the ones that trip an analyzer.

Run:  python -m tokenjam_fleet.agents.pr_summarizer
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import PULL_REQUESTS

SERVICE_NAME = "pr-summarizer"
DEPARTMENT = "engineering"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose


def build_prompts() -> list[str]:
    return [
        f"Summarize this pull request in one sentence:\n\n{body}"
        for _id, body in PULL_REQUESTS
    ]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()
    for (pr_id, _body), prompt in zip(PULL_REQUESTS, build_prompts()):
        resp = client.messages.create(
            model=MODEL,
            max_tokens=80,
            messages=[{"role": "user", "content": prompt}],
        )
        text = resp.content[0].text.strip() if resp.content else ""
        print(f"{pr_id}: {text}")


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
