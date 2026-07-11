"""One-call OpenTelemetry bootstrap that streams an agent's gen_ai.* spans to
TokenJam Cloud. THIS IS THE ONBOARDING SNIPPET — the same few lines a customer
drops into their own agent. It installs OpenLLMetry (Traceloop), which patches
the Anthropic / OpenAI SDKs to emit OTel GenAI-semconv spans, and points the
OTLP exporter at TokenJam Cloud with the two-header ingest auth.

TokenJam Cloud ingests OTel at ``<endpoint>/v1/traces`` (stock OTLP/HTTP path,
un-prefixed). Auth is the two headers ``X-TokenJam-Org`` and
``Authorization: Bearer <ingest key>``. Department is NOT sent — each agent
lands in Cloud under its ``service.name`` and is assigned to a department in the
Cloud UI's Unassigned queue.

No Traceloop SaaS API key is needed: overriding the endpoint routes OTLP to
TokenJam Cloud rather than Traceloop's own backend.
"""
import os

from traceloop.sdk import Traceloop


def init_telemetry(agent_name: str) -> None:
    """Initialise telemetry for a single agent.

    Reads config from the environment:
      - ``TOKENJAM_CLOUD_ENDPOINT`` (default: the hosted Cloud API)
      - ``TOKENJAM_ORG_ID``   (required — your org id from Cloud → Settings)
      - ``TOKENJAM_INGEST_KEY`` (required — your ingest key from Cloud → Settings)

    ``agent_name`` becomes the OTel ``service.name`` and is the agent's identity
    in TokenJam Cloud.
    """
    endpoint = os.environ.get(
        "TOKENJAM_CLOUD_ENDPOINT", "https://tokenjam-cloud-api.onrender.com"
    )
    org = os.environ["TOKENJAM_ORG_ID"]
    key = os.environ["TOKENJAM_INGEST_KEY"]

    # Primary form: pass exporter config as kwargs. Supported by the pinned
    # traceloop-sdk (>=0.40, verified on 0.62.x). If you pin an older SDK that
    # does NOT accept `api_endpoint=`/`headers=`, use the env-based fallback
    # documented in the README (OTEL_EXPORTER_OTLP_ENDPOINT /
    # OTEL_EXPORTER_OTLP_HEADERS) and drop those two kwargs here.
    Traceloop.init(
        app_name=agent_name,
        api_endpoint=endpoint,  # OTLP/HTTP exporter POSTs to <endpoint>/v1/traces
        headers={"X-TokenJam-Org": org, "Authorization": f"Bearer {key}"},
        resource_attributes={"service.name": agent_name},  # agent identity in Cloud
        disable_batch=False,
    )
