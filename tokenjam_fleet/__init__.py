"""tokenjam-fleet — the Northwind AI demo fleet: runnable example agents that
stream gen_ai.* OpenTelemetry over OTLP to any backend.

Northwind AI is a made-up company. This is illustrative example code, not a real
business workload — no real data. See README.md.
"""

__all__ = ["init_telemetry"]

from tokenjam_fleet.otel import init_telemetry
