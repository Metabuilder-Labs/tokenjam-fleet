"""One-call OpenTelemetry setup for an example agent.

Installs OpenLLMetry (Traceloop), which patches the Anthropic / OpenAI SDKs to
emit OTel GenAI-semconv (``gen_ai.*``) spans, and exports them over OTLP to
whatever backend you configure. The destination is the standard OTLP exporter
environment:

  - ``OTEL_EXPORTER_OTLP_ENDPOINT`` — your OTLP/HTTP endpoint (spans are POSTed
    to ``<endpoint>/v1/traces``).
  - ``OTEL_EXPORTER_OTLP_HEADERS`` — header auth, if your backend needs it, as
    comma-separated ``key=value`` pairs.

Any OTLP-compatible backend works; ``.env.example`` includes one worked
configuration. ``agent_name`` becomes the OTel ``service.name`` — the agent's
identity in your backend — and ``department`` becomes ``service.namespace``, so a
backend can group agents by the team that owns them.

No Traceloop SaaS key is needed: overriding the endpoint routes OTLP to your own
backend rather than Traceloop's.
"""
import os

from traceloop.sdk import Traceloop


def _parse_otlp_headers(raw: str | None) -> dict[str, str] | None:
    """Parse ``OTEL_EXPORTER_OTLP_HEADERS`` (comma-separated ``key=value``)."""
    headers: dict[str, str] = {}
    for pair in (raw or "").split(","):
        if "=" in pair:
            key, value = pair.split("=", 1)
            headers[key.strip()] = value.strip()
    return headers or None


def init_telemetry(agent_name: str, department: str | None = None) -> None:
    """Initialise telemetry for a single agent, exporting to your OTLP backend.

    ``agent_name`` becomes the OTel ``service.name`` (the agent's identity).
    ``department``, when given, becomes the OTel ``service.namespace`` resource
    attribute — a standard grouping key, so a backend can roll the fleet up by
    the team that owns each agent (Engineering, Marketing, Sales, ...).
    """
    endpoint = os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT")
    if not endpoint:
        raise RuntimeError(
            "Set OTEL_EXPORTER_OTLP_ENDPOINT to your OTLP backend "
            "(see .env.example) before initialising telemetry."
        )
    resource_attributes: dict[str, str] = {"service.name": agent_name}
    if department:
        resource_attributes["service.namespace"] = department  # department grouping
    Traceloop.init(
        app_name=agent_name,
        api_endpoint=endpoint,  # OTLP/HTTP exporter POSTs to <endpoint>/v1/traces
        headers=_parse_otlp_headers(os.environ.get("OTEL_EXPORTER_OTLP_HEADERS")),
        resource_attributes=resource_attributes,
        disable_batch=False,
    )
