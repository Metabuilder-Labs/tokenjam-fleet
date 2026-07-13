"""Run the whole Northwind AI fleet once.

    python -m tokenjam_fleet            # run every agent (needs API keys + OTLP)
    python -m tokenjam_fleet --dry-run  # build every prompt, emit nothing

The default run drives each agent once so telemetry populates immediately: point
the OTLP exporter at your backend (see .env.example) and watch all seven cost
patterns light up. Every call is kept small and cheap on purpose — the goal is
representative spans, not real work.

Agents whose provider key is missing are SKIPPED with a clear message rather than
crashing the run. ``--dry-run`` needs no keys and no backend: it just prints the
prompts each agent would send, which is handy for CI / offline validation.
"""
import argparse
import os
import sys

from tokenjam_fleet.agents import load_agents

# Which env var each provider needs.
_PROVIDER_KEY = {
    "anthropic": "ANTHROPIC_API_KEY",
    "openai": "OPENAI_API_KEY",
}


def _dry_run() -> int:
    """Build and print every agent's prompts. No API calls, no telemetry."""
    for agent in load_agents():
        print(f"\n=== {agent.SERVICE_NAME}  [{agent.DEPARTMENT}]  ({agent.PROVIDER}) ===")
        for i, prompt in enumerate(agent.build_prompts(), 1):
            preview = prompt.replace("\n", " ")
            if len(preview) > 100:
                preview = preview[:97] + "..."
            print(f"  {i}. {preview}")
    print("\nDry run complete — no API calls made, no telemetry emitted.")
    return 0


def _live_run() -> int:
    """Run every agent once, skipping any whose provider key is missing."""
    from dotenv import load_dotenv

    load_dotenv()

    if not os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT"):
        print(
            "OTEL_EXPORTER_OTLP_ENDPOINT is not set — spans have nowhere to go.\n"
            "Copy .env.example to .env and set your OTLP backend (or use "
            "--dry-run to validate prompts without a backend).",
            file=sys.stderr,
        )
        return 1

    ran = 0
    skipped = 0
    failed = []
    for agent in load_agents():
        key = _PROVIDER_KEY.get(agent.PROVIDER)
        if key and not os.environ.get(key):
            print(f"SKIP {agent.SERVICE_NAME}: {key} not set (provider {agent.PROVIDER}).")
            skipped += 1
            continue
        print(f"\n=== {agent.SERVICE_NAME}  [{agent.DEPARTMENT}] ===")
        try:
            agent.run()
            ran += 1
        except Exception as exc:  # keep the fleet going if one agent fails
            print(f"ERROR {agent.SERVICE_NAME}: {exc}", file=sys.stderr)
            failed.append(agent.SERVICE_NAME)

    print(
        f"\nFleet run complete — {ran} ran, {skipped} skipped (no key), "
        f"{len(failed)} failed."
    )
    if failed:
        print(f"Failed agents: {', '.join(failed)}", file=sys.stderr)
    # Non-zero if any agent errored (a run masked by a green exit is useless in
    # CI), or if nothing ran at all (every agent skipped / no keys).
    return 1 if failed or ran == 0 else 0


def main() -> int:
    parser = argparse.ArgumentParser(prog="tokenjam_fleet", description=__doc__)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Build every agent's prompts and emit nothing (no API calls, no keys needed).",
    )
    args = parser.parse_args()
    return _dry_run() if args.dry_run else _live_run()


if __name__ == "__main__":
    raise SystemExit(main())
