"""lead-qualifier — Sales dept — exercises a SCRIPT pattern.

Scores a batch of inbound leads into a fixed set of tiers. Every call has the
SAME shape: one tool (``score_lead``) with the same argument schema, invoked once
per lead. That repeated ``(tool, arg-shape)`` signature is exactly what a cost
tool clusters on — a deterministic-script candidate (much of this could be a
rules table rather than an LLM call per lead).

Honesty note: it's a *structural shape match* — "review before replacing with a
script", never an automatic rewrite.

Run:  python -m tokenjam_fleet.agents.lead_qualifier
"""
import json

from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import LEAD_TIERS, LEADS

SERVICE_NAME = "lead-qualifier"
DEPARTMENT = "sales"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose

# One fixed tool schema, reused identically for every lead.
SCORE_TOOL = {
    "name": "score_lead",
    "description": "Assign an inbound lead to exactly one sales tier.",
    "input_schema": {
        "type": "object",
        "properties": {
            "tier": {"type": "string", "enum": LEAD_TIERS},
            "confidence": {"type": "number"},
        },
        "required": ["tier", "confidence"],
    },
}


def build_prompts() -> list[str]:
    return [f"Score this Northwind AI lead:\n\n{lead}" for lead in LEADS]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()
    for lead, prompt in zip(LEADS, build_prompts()):
        resp = client.messages.create(
            model=MODEL,
            max_tokens=100,
            tools=[SCORE_TOOL],
            tool_choice={"type": "tool", "name": "score_lead"},
            messages=[{"role": "user", "content": prompt}],
        )
        tier = "unknown"
        for block in resp.content:
            if getattr(block, "type", None) == "tool_use":
                tier = block.input.get("tier", "unknown")
        print(f"[{tier}] {lead}")

    # Echo the fixed schema once so it's visible this is a deterministic shape.
    print("\nEvery call used this identical tool schema:")
    print(json.dumps(SCORE_TOOL["input_schema"], indent=2))


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
