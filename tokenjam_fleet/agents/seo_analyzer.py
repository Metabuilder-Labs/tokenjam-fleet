"""seo-analyzer — Marketing dept — exercises a VERBOSITY pattern.

Writes a meta description for each page. A meta description needs to be terse —
about 155 characters — but this agent is deliberately told to "explain your
reasoning in full" and given a large ``max_tokens``, so it emits far more output
than the task warrants. A cost tool flags the mismatch between a tiny required
answer and a large, verbose completion.

Honesty note: this is a *structural* signal — long output for a task that needs a
short one — a candidate to review, not proof the output was wasted.

Run:  python -m tokenjam_fleet.agents.seo_analyzer
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import SEO_PAGES

SERVICE_NAME = "seo-analyzer"
DEPARTMENT = "marketing"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose

# Deliberately invites a long answer for a task whose real output is one line.
VERBOSE_INSTRUCTION = (
    "Write a meta description for this page. Before you give it, explain your "
    "reasoning in full: discuss the target keywords, the search intent, the "
    "tone, three alternative phrasings you considered and why you rejected each, "
    "and how you would A/B test it. Be thorough and leave nothing out."
)


def build_prompts() -> list[str]:
    return [
        f"{VERBOSE_INSTRUCTION}\n\nPage: {slug}\nSummary: {summary}"
        for slug, summary in SEO_PAGES
    ]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()
    for (slug, _summary), prompt in zip(SEO_PAGES, build_prompts()):
        resp = client.messages.create(
            model=MODEL,
            max_tokens=600,  # far more than a 155-char meta description needs
            messages=[{"role": "user", "content": prompt}],
        )
        print(f"=== {slug} ===")
        print(resp.content[0].text if resp.content else "")
        print()


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
