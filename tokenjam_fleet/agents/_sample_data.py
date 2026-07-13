"""Fake, illustrative data for the Northwind AI demo fleet.

All content here is invented for a made-up company, **Northwind AI** (a
fictional B2B software company running a fleet of internal LLM agents). Nothing
in this file is real business data — no real customers, no real prospects, no
real financials, no real strategy.
"""

# --- Marketing / content-drafter: blog topics (clean baseline) -------------
BLOG_TOPICS = [
    "How Northwind AI keeps its data pipelines healthy during a traffic spike",
    "Three signs your team is ready to adopt automated release notes",
    "A field guide to writing incident retros people actually read",
]

# --- Marketing / seo-analyzer: pages to write meta descriptions for --------
# The task needs a terse one-line answer; the agent is told to be verbose.
SEO_PAGES = [
    ("pricing", "Northwind AI pricing page: per-seat plans, usage add-ons, and a free tier."),
    ("docs-quickstart", "Quickstart guide for connecting your first data source to Northwind AI."),
    ("changelog", "Product changelog listing recent Northwind AI releases and fixes."),
]

# --- Finance / invoice-parser: invoices sharing ONE long system prompt -----
# The point is that the same long instruction preamble is re-sent per call.
INVOICES = [
    (
        "INV-1042",
        "Vendor: Contoso Cloud Hosting. Period: March. Line items: compute "
        "$1,240.00, storage $312.50, egress $88.20. Net 30. PO #NW-3391.",
    ),
    (
        "INV-1043",
        "Vendor: Fabrikam Analytics. Period: March. Line items: seat licenses "
        "$2,000.00, onboarding $500.00. Net 15. PO #NW-3392.",
    ),
    (
        "INV-1044",
        "Vendor: Wingtip Design. Period: March. Line items: brand refresh "
        "$4,800.00, icon set $600.00. Net 30. PO #NW-3393.",
    ),
]

# --- Finance / expense-categorizer: expense lines classified per item ------
EXPENSES = [
    "Team lunch at a conference, 6 people, $214.00",
    "Annual subscription to a monitoring SaaS, $1,188.00",
    "Round-trip flight for a customer on-site, $612.40",
    "Bulk order of laptop stands for the office, $340.00",
]

EXPENSE_CATEGORIES = ["travel", "meals", "software", "office", "other"]

# --- Sales / lead-qualifier: leads scored via ONE call shape ---------------
LEADS = [
    "Series B fintech, 400 employees, evaluating three vendors, budget approved.",
    "Solo founder kicking the tires, no budget yet, downloaded the free tier.",
    "Enterprise retailer, 12,000 employees, RFP due next month, exec sponsor named.",
    "Student on the free tier asking about a research discount.",
    "Mid-market SaaS, 120 employees, trialing now, asked for a security review.",
]

LEAD_TIERS = ["hot", "warm", "cold", "disqualified"]

# --- Sales / email-drafter: outreach emails re-deriving ONE skeleton -------
# Each run re-plans the same 4-step outline from scratch instead of reusing it.
PROSPECTS = [
    ("Ada, VP Eng at Contoso", "slow, manual release notes"),
    ("Grace, Head of Data at Fabrikam", "no visibility into pipeline cost"),
    ("Alan, CTO at Wingtip", "on-call fatigue from noisy alerts"),
]

# --- Engineering / pr-summarizer: PR diffs to summarize (clean baseline) ---
PULL_REQUESTS = [
    (
        "PR #812",
        "Adds retry-with-backoff to the ingest client; caps at 3 attempts and "
        "logs the final failure. Touches ingest/client.py and its unit tests.",
    ),
    (
        "PR #813",
        "Fixes a timezone bug in the daily rollup — dates were cast in local "
        "time, causing off-by-one buckets near midnight UTC.",
    ),
]

# --- Engineering / code-reviewer: snippets a subagent reviews --------------
CODE_SNIPPETS = [
    (
        "utils/slugify.py",
        "def slugify(s):\n    return s.strip().lower().replace(' ', '-')\n",
    ),
    (
        "utils/pluralize.py",
        "def pluralize(n, word):\n    return word if n == 1 else word + 's'\n",
    ),
]

# --- Product / roadmap-assistant: a tiny local 'knowledge base' ------------
KB = {
    "retention": "Northwind AI stores raw telemetry for 30 days and rollups for "
    "13 months on the standard plan.",
    "regions": "Northwind AI runs in three regions today: us-east, eu-west, and "
    "ap-south; data stays in its region of ingest.",
    "sla": "The standard plan targets 99.9% monthly uptime; enterprise adds a "
    "99.95% target with a credit schedule.",
}

# === Clean-baseline sample data for the newer agents =======================
# Small, fictional inputs for the healthy agents added to mirror the Cloud demo.
# None of these trip an analyzer: cheap model, short prompt, short answer.

# --- Engineering / ci-triage-bot: a CI failure log to summarize ------------
CI_FAILURE_LOG = (
    "FAILED tests/ingest/test_client.py::test_retry_backoff - "
    "ConnectionError: max retries (3) exceeded connecting to localhost:7391. "
    "Last attempt timed out after 2.0s. 1 failed, 214 passed in 41.2s."
)

# --- Engineering / test-generator: a small function to write one test for --
FUNCTION_UNDER_TEST = (
    "def clamp(value, low, high):\n"
    "    return max(low, min(value, high))\n"
)

# --- Marketing / campaign-copy: a product angle to write a headline for ----
CAMPAIGN_BRIEF = (
    "New feature: Northwind AI now auto-groups agents by department so teams "
    "can see spend per team at a glance. Audience: engineering leaders."
)

# --- Sales / deal-summarizer: a deal's raw status notes to summarize -------
DEAL_NOTES = (
    "Acme Robotics — mid-market, 300 seats. Trial ends Friday; champion is the "
    "VP Eng, blocker is a pending security review. Verbal budget approved."
)

# --- Product / spec-writer: a feature idea to turn into a 3-bullet spec -----
FEATURE_IDEA = (
    "Let users pin a saved cost view to their dashboard home so they don't "
    "re-apply the same department + window filters every visit."
)

# --- HR / resume-screener: a resume snippet + role to score against --------
RESUME_SNIPPET = (
    "5 years backend Python, led a 4-person data platform team, shipped an "
    "OTel-based telemetry pipeline. Some Kubernetes, no prior LLM work."
)
RESUME_ROLE = "Senior Backend Engineer (data/telemetry)"

# --- HR / policy-qa-bot: a short HR-policy question ------------------------
POLICY_QUESTION = "How many days of paid time off do full-time employees accrue per year?"

# --- HR / onboarding-assistant: a new-hire role to produce a day-1 item ----
NEW_HIRE_ROLE = "Software Engineer, Platform team"
