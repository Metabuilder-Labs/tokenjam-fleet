"""expense-categorizer — Finance dept — exercises a TRIM pattern.

Categorizes expense lines. The system prompt is bloated with low-signal "scar
tissue": stale caveats, redundant restatements, and historical notes that no
longer change the answer, all re-sent on every call. A cost tool flags large
low-significance regions of that prompt as trim candidates — text you could cut
without changing behavior.

Honesty note: these are *predicted* low-significance regions — review before
editing, never an automatic rewrite.

Run:  python -m tokenjam_fleet.agents.expense_categorizer
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import EXPENSE_CATEGORIES, EXPENSES

SERVICE_NAME = "expense-categorizer"
DEPARTMENT = "finance"
PROVIDER = "anthropic"

MODEL = "claude-3-5-haiku-latest"  # cheap on purpose

# Deliberately bloated with low-signal filler re-sent on every call. The actual
# instruction is one sentence; the rest is scar tissue.
BLOATED_SYSTEM_PROMPT = (
    "You are the expense categorization assistant. Please note that this prompt "
    "has been revised many times over the years and some of the guidance below "
    "may feel repetitive; that is expected and you should simply follow it. "
    "Historically, an earlier version of this assistant once mis-categorized a "
    "team offsite as software, which caused a lengthy discussion in the finance "
    "channel, so please be careful, though the specific rule that caused it was "
    "removed long ago and no longer applies. As has always been the case, and as "
    "was reiterated in several past updates, and as remains true today, your job "
    "is simply to pick the single best category. Remember, as noted above and as "
    "will be noted again, to pick exactly one category. It is worth repeating, "
    "for the avoidance of any doubt, that exactly one category should be chosen. "
    "Do not overthink it. Do not add commentary. Do not apologize. Do not explain "
    "your reasoning at length. (These reminders are intentionally verbose to "
    "illustrate low-signal prompt text.)\n\n"
    f"Choose exactly one category from: {', '.join(EXPENSE_CATEGORIES)}."
)


def build_prompts() -> list[str]:
    return [f"Categorize this expense: {line}" for line in EXPENSES]


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()
    for line, prompt in zip(EXPENSES, build_prompts()):
        resp = client.messages.create(
            model=MODEL,
            max_tokens=20,
            system=BLOATED_SYSTEM_PROMPT,  # mostly low-signal, re-sent every call
            messages=[{"role": "user", "content": prompt}],
        )
        category = resp.content[0].text.strip() if resp.content else "unknown"
        print(f"[{category}] {line}")


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
