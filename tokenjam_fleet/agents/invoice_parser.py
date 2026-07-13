"""invoice-parser — Finance dept — exercises a CACHE pattern.

Extracts structured fields from a batch of invoices one at a time, re-sending the
SAME long system prompt (a detailed extraction spec + field schema) on every call
WITHOUT any ``cache_control`` breakpoint. Because that large prefix is identical
across calls, a cost tool flags it as a caching opportunity — a stable prefix that
could ride prompt caching instead of being re-billed at full input rate each time.

Honesty note: figures are "estimated recoverable", never "guaranteed savings".

Run:  python -m tokenjam_fleet.agents.invoice_parser
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import INVOICES

SERVICE_NAME = "invoice-parser"
DEPARTMENT = "finance"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose

# A long, STABLE system prompt re-sent verbatim on every call, with NO
# cache_control breakpoint — exactly the stable prefix prompt caching is for.
SYSTEM_PROMPT = (
    "You are the accounts-payable extraction assistant for Northwind AI. For "
    "every invoice, return the fields below and nothing else. Follow this spec "
    "on every call without exception:\n"
    "- vendor: the billing party's name, verbatim.\n"
    "- period: the billing period stated on the invoice.\n"
    "- line_items: each described item with its amount, in order.\n"
    "- subtotal: the sum of line items you can see; do not invent a total.\n"
    "- terms: the net payment terms (e.g. Net 30).\n"
    "- po_number: the purchase-order reference if present, else null.\n"
    "Rules: never guess a field that is absent — use null. Never convert "
    "currencies. Preserve amounts exactly as written, including cents. Do not "
    "add commentary, apologies, or formatting beyond the requested fields. This "
    "instruction block is identical for every invoice you process, which is the "
    "point: it is a large, stable prefix re-sent on every request."
)


def build_prompts() -> list[str]:
    return [f"Extract fields from this invoice:\n\n{body}" for _id, body in INVOICES]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()
    for (inv_id, _body), prompt in zip(INVOICES, build_prompts()):
        resp = client.messages.create(
            model=MODEL,
            max_tokens=200,
            system=SYSTEM_PROMPT,  # identical prefix on every call, no cache_control
            messages=[{"role": "user", "content": prompt}],
        )
        print(f"=== {inv_id} ===")
        print(resp.content[0].text)
        print()


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
