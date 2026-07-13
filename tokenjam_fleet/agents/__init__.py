"""Example agents for the Northwind AI demo fleet.

Each agent module exports a small, uniform surface so the fleet runner can drive
them all the same way:

- ``SERVICE_NAME`` — the OTel ``service.name`` (the agent's identity).
- ``DEPARTMENT``   — the OTel ``service.namespace`` (the team that owns it).
- ``PROVIDER``     — ``"anthropic"`` or ``"openai"`` (which API key it needs).
- ``build_prompts()`` — the prompts it would send, with NO API call (dry-run).
- ``run()``        — init telemetry, then make the (small, cheap) real calls.

Seven agents deliberately exercise one LLM-cost anti-pattern each; the rest are
healthy clean baselines. See the README fleet table for the agent -> anti-pattern
-> analyzer mapping.
"""
from importlib import import_module
from types import ModuleType

# Module name -> imported lazily by the runner. Kept as a plain list so the
# ordering in the runner output is stable and obvious.
AGENT_MODULES = [
    # Engineering
    "pr_summarizer",  # engineering   — clean baseline
    "code_reviewer",  # engineering   — subagent
    "ci_triage_bot",  # engineering   — clean baseline
    "test_generator",  # engineering  — clean baseline
    # Marketing
    "content_drafter",  # marketing   — clean baseline
    "seo_analyzer",  # marketing      — verbosity
    "campaign_copy",  # marketing     — clean baseline
    # Sales
    "lead_qualifier",  # sales        — script
    "email_drafter",  # sales         — reuse
    "deal_summarizer",  # sales       — clean baseline
    # Finance
    "invoice_parser",  # finance      — cache
    "expense_categorizer",  # finance — trim
    # Product
    "roadmap_assistant",  # product   — downsize
    "spec_writer",  # product         — clean baseline
    # HR
    "resume_screener",  # hr          — clean baseline
    "policy_qa_bot",  # hr            — clean baseline
    "onboarding_assistant",  # hr     — clean baseline
]


def load_agents() -> list[ModuleType]:
    """Import and return every agent module in the fleet, in listed order."""
    return [import_module(f"{__name__}.{name}") for name in AGENT_MODULES]
