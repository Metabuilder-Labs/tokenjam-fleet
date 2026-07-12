# tokenjam-fleet

A small fleet of **runnable example LLM agents**, each instrumented with
OpenTelemetry. They emit standard `gen_ai.*` spans (token usage, model, cost) via
[OpenLLMetry](https://github.com/traceloop/openllmetry) and export them over OTLP
to **whatever observability backend you point them at**.

Each agent deliberately exercises a different **LLM-cost anti-pattern** — an
oversized model for a trivial task, an identical long prompt prefix re-sent on
every call, a fixed tool/arg shape repeated per item — so once the telemetry
lands you can watch a cost tool light up on real (if synthetic) usage.

Illustrative example code only: a made-up company, *Acme Robotics*, and no real
business data.

The reusable piece is [`tokenjam_fleet/otel.py`](tokenjam_fleet/otel.py) — a
one-call OpenTelemetry bootstrap you can drop into your own agent.

---

## Quick start

### 1. Install

```bash
pip install -r requirements.txt   # or: pip install -e .
```

### 2. Point it at an OTLP backend

```bash
cp .env.example .env
```

Set the standard OTLP exporter variables — any OTLP-compatible backend works (a
local OpenTelemetry Collector, a hosted platform, etc.):

```bash
OTEL_EXPORTER_OTLP_ENDPOINT=<your OTLP endpoint>
OTEL_EXPORTER_OTLP_HEADERS=<header auth, if your backend needs it>
```

`.env.example` includes one worked configuration you can uncomment. Also set
`ANTHROPIC_API_KEY` / `OPENAI_API_KEY` for the agents.

### 3. Run an agent

```bash
python -m tokenjam_fleet.agents.content_writer
```

Each agent registers its `service.name` (e.g. `content_writer`) — that's how it
shows up in your backend, where you can group and attribute it however that tool
allows.

To instrument your own agent, it's two lines:

```python
from tokenjam_fleet.otel import init_telemetry   # or paste otel.py into your app

init_telemetry("my_agent")   # everything after this emits gen_ai.* over OTLP
```

Under the hood the bootstrap installs OpenLLMetry (which patches the Anthropic /
OpenAI SDKs to emit OTel GenAI-semconv spans) and points the OTLP/HTTP exporter
at your configured endpoint.

---

## The fleet

Four agents on **cheap models** (cheap is the point), each exercising a distinct
cost anti-pattern:

| Agent | Task | Cost anti-pattern it exercises |
|---|---|---|
| `content_writer` | single-shot post writer | — (a healthy baseline for contrast) |
| `research_assistant` | trivial tool-calling task (OpenAI Agents SDK) | runs on an **oversized model** — a candidate to downsize |
| `doc_summarizer` | summarize a batch of docs | re-sends **one long identical prompt prefix** every call — a caching / reuse opportunity |
| `ticket_classifier` | classify a batch of tickets | same **fixed `(tool, arg-shape)`** per item — a deterministic-script shape |

```bash
python -m tokenjam_fleet.agents.research_assistant
python -m tokenjam_fleet.agents.doc_summarizer
python -m tokenjam_fleet.agents.ticket_classifier
```

These are *structural* patterns, not guarantees — an oversized model is a
**candidate** to review, not proof a smaller one would have worked. A cost tool
such as [TokenJam](https://github.com/Metabuilder-Labs/tokenjam) surfaces them as
downsize / cache / reuse / script findings, framed as *estimated recoverable*.

---

## OTLP config

The bootstrap reads the standard OTLP exporter environment
(`OTEL_EXPORTER_OTLP_ENDPOINT`, `OTEL_EXPORTER_OTLP_HEADERS`) and passes it to
`Traceloop.init(...)`. No Traceloop SaaS key is required — the endpoint override
routes OTLP to your own backend. Header auth (if any) goes in
`OTEL_EXPORTER_OTLP_HEADERS` as comma-separated `key=value` pairs.

---

## Links

- **OpenLLMetry:** https://github.com/traceloop/openllmetry
- **TokenJam** (open-source LLM cost tool): https://github.com/Metabuilder-Labs/tokenjam

## License

MIT — see [LICENSE](LICENSE).
