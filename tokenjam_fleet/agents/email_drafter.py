"""email-drafter — Sales dept — exercises a REUSE pattern.

Drafts a cold outreach email for each prospect. Every run re-derives the SAME
4-step outline from scratch — restate the pain, tie it to a capability, add one
proof point, end with a soft ask — instead of reusing a saved skeleton and only
filling the per-prospect blanks. A cost tool clusters these repeated planning
skeletons and flags the re-planning as reusable: extract it once as a template,
stop paying to re-derive it every run.

Honesty note: figures are "estimated recoverable", never "guaranteed savings".

Run:  python -m tokenjam_fleet.agents.email_drafter
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import PROSPECTS

SERVICE_NAME = "email-drafter"
DEPARTMENT = "sales"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose

# The prompt re-asks the model to derive the SAME outline every run, rather than
# handing it a saved template. That repeated planning is the reuse candidate.
PLANNING_PREAMBLE = (
    "You are drafting a cold outreach email for Northwind AI. First, from "
    "scratch, work out the right structure for a good cold email: how to open, "
    "how to establish relevance, how to introduce the product without a hard "
    "sell, where to place a single proof point, and how to close with a low-"
    "friction ask. Lay out that plan, then write the email following it. Repeat "
    "this planning for every prospect — do not assume a fixed template."
)


def build_prompts() -> list[str]:
    return [
        f"{PLANNING_PREAMBLE}\n\nProspect: {who}\nTheir pain: {pain}"
        for who, pain in PROSPECTS
    ]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()
    for (who, _pain), prompt in zip(PROSPECTS, build_prompts()):
        resp = client.messages.create(
            model=MODEL,
            max_tokens=350,
            messages=[{"role": "user", "content": prompt}],
        )
        print(f"=== {who} ===")
        print(resp.content[0].text if resp.content else "")
        print()


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
