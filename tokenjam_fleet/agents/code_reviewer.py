"""code-reviewer — Engineering dept — exercises a SUBAGENT pattern.

An orchestrator that, for each tiny code snippet, spawns a "reviewer" sub-agent
running on an OVERSIZED model to do trivially light work (a one-line lint on a
two-line function). Spending a heavy model on a light subtask is the sub-agent
right-sizing candidate — a cost tool keys on the per-subagent spend and flags the
sub-agent as over-provisioned for what it actually does.

We model the sub-agent as a plain nested model call (no extra framework): the
orchestrator picks the file, the "sub-agent" call does the review. Both spans
carry this agent's identity; the point is the heavy model on the light subtask.

Honesty note: this is a *structural* candidate — right-size and review, never an
automatic downgrade.

Run:  python -m tokenjam_fleet.agents.code_reviewer
"""
from tokenjam_fleet import init_telemetry
from tokenjam_fleet.agents._sample_data import CODE_SNIPPETS

SERVICE_NAME = "code-reviewer"
DEPARTMENT = "engineering"
PROVIDER = "anthropic"

# Orchestrator uses a cheap model; the sub-agent is deliberately oversized for
# the trivial review it performs.
ORCHESTRATOR_MODEL = "claude-3-5-haiku-latest"
SUBAGENT_MODEL = "claude-opus-4-20250514"  # oversized for a one-line lint


def build_prompts() -> list[str]:
    """Both the orchestrator and sub-agent prompts, for dry-run inspection."""
    prompts: list[str] = []
    for path, code in CODE_SNIPPETS:
        prompts.append(f"[orchestrator] Which file should be reviewed next? {path}")
        prompts.append(
            f"[subagent] Review this snippet and reply with one short note:\n\n"
            f"# {path}\n{code}"
        )
    return prompts


def run() -> None:
    init_telemetry(SERVICE_NAME, DEPARTMENT)

    from anthropic import Anthropic

    client = Anthropic()

    for path, code in CODE_SNIPPETS:
        # Orchestrator step (cheap): decide what to review.
        client.messages.create(
            model=ORCHESTRATOR_MODEL,
            max_tokens=20,
            messages=[
                {
                    "role": "user",
                    "content": f"Confirm we should review {path}. Answer 'yes'.",
                }
            ],
        )

        # Sub-agent step (oversized model, trivial task).
        review = client.messages.create(
            model=SUBAGENT_MODEL,
            max_tokens=60,
            messages=[
                {
                    "role": "user",
                    "content": (
                        "You are a code-review sub-agent. Give one short note on "
                        f"this snippet:\n\n# {path}\n{code}"
                    ),
                }
            ],
        )
        note = review.content[0].text.strip() if review.content else ""
        print(f"=== {path} (reviewed by sub-agent on {SUBAGENT_MODEL}) ===")
        print(note)
        print()


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    run()
