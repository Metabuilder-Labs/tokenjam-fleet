"""doc_summarizer — Ops dept — exercises a CACHE / REUSE pattern.

Summarizes a batch of docs one at a time, re-sending the SAME long system prompt
(a detailed style + policy preamble) on every call. Because that large prefix is
identical across calls, a cost tool flags it as a caching / reuse opportunity — a
stable prefix that could ride prompt caching, plus a repeated preamble worth
factoring out.

Honesty note: figures are "estimated recoverable", never "guaranteed savings".

Run:  python -m tokenjam_fleet.agents.doc_summarizer
"""
from dotenv import load_dotenv

from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import DOCS

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose

# A deliberately long, STABLE system prompt re-sent verbatim on every call.
# In a real workload this would be a big style guide / policy doc — the kind of
# stable prefix prompt caching is built for.
SYSTEM_PROMPT = (
    "You are the documentation summarizer for Acme Robotics, a maker of "
    "autonomous warehouse robots. Follow these rules on every summary without "
    "exception:\n"
    "1. Write in plain English at an eighth-grade reading level.\n"
    "2. Never invent facts not present in the source document.\n"
    "3. Preserve every safety-critical instruction verbatim; do not paraphrase "
    "safety limits, speeds, or distances.\n"
    "4. Keep summaries under 60 words.\n"
    "5. Lead with the single most important action the reader must take.\n"
    "6. Use no marketing language, no adjectives of praise, and no exclamation "
    "marks.\n"
    "7. If the document describes a checklist, keep it as a short ordered list.\n"
    "8. Assume the reader is a warehouse floor operator, not an engineer.\n"
    "This instruction block is identical for every document you summarize."
)


def main() -> None:
    load_dotenv()
    init_telemetry("doc_summarizer")

    from anthropic import Anthropic

    client = Anthropic()

    for name, body in DOCS:
        resp = client.messages.create(
            model=MODEL,
            max_tokens=120,
            system=SYSTEM_PROMPT,  # identical prefix on every call
            messages=[{"role": "user", "content": f"Summarize this doc:\n\n{body}"}],
        )
        print(f"=== {name} ===")
        print(resp.content[0].text)
        print()


if __name__ == "__main__":
    main()
