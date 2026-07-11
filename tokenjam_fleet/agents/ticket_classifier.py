"""ticket_classifier — Support dept — trips SCRIPT.

Classifies a batch of support tickets into a fixed set of categories. Every call
has the SAME shape: one tool (``classify_ticket``) with the same argument schema,
invoked once per ticket. That repeated ``(tool, arg-shape)`` signature is exactly
what TokenJam's ``script`` analyzer clusters on — it flags the loop as a
deterministic-script candidate (you may not need an LLM call per ticket at all).

Honesty note: ``script`` reports a *structural shape match* — "review before
replacing with a script", never an automatic rewrite.

Run:  python -m tokenjam_fleet.agents.ticket_classifier
"""
import json

from dotenv import load_dotenv

from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import TICKET_CATEGORIES, TICKETS

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose

# One fixed tool schema, reused identically for every ticket.
CLASSIFY_TOOL = {
    "name": "classify_ticket",
    "description": "Assign a support ticket to exactly one category.",
    "input_schema": {
        "type": "object",
        "properties": {
            "category": {"type": "string", "enum": TICKET_CATEGORIES},
            "confidence": {"type": "number"},
        },
        "required": ["category", "confidence"],
    },
}


def main() -> None:
    load_dotenv()
    init_telemetry("ticket_classifier")

    from anthropic import Anthropic

    client = Anthropic()

    for ticket in TICKETS:
        resp = client.messages.create(
            model=MODEL,
            max_tokens=100,
            tools=[CLASSIFY_TOOL],
            tool_choice={"type": "tool", "name": "classify_ticket"},
            messages=[
                {
                    "role": "user",
                    "content": f"Classify this Acme Robotics ticket:\n\n{ticket}",
                }
            ],
        )
        category = "unknown"
        for block in resp.content:
            if getattr(block, "type", None) == "tool_use":
                category = block.input.get("category", "unknown")
        print(f"[{category}] {ticket}")

    # Echo the fixed schema once so it's visible this is a deterministic shape.
    print("\nEvery call used this identical tool schema:")
    print(json.dumps(CLASSIFY_TOOL["input_schema"], indent=2))


if __name__ == "__main__":
    main()
