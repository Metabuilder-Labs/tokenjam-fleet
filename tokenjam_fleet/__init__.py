"""tokenjam-fleet — a small fleet of runnable example agents that stream
gen_ai.* OpenTelemetry to TokenJam Cloud.

This is illustrative example code, not a real business workload. See README.md.
"""

__all__ = ["init_telemetry"]

from tokenjam_fleet.otel import init_telemetry
