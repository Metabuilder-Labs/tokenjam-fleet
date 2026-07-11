# tokenjam-fleet

A small fleet of **runnable example agents** that stream `gen_ai.*` OpenTelemetry
to **TokenJam Cloud** (the hosted cost dashboard; the open-source tool is
[TokenJam](https://github.com/Metabuilder-Labs/tokenjam)). Point Cloud at this
fleet and you'll see per-department and per-provider spend — and each agent
deliberately trips a different TokenJam analyzer.

This is **illustrative example code** built against a made-up company, *Acme
Robotics*. It is not a real workload and contains no real business data.

The reusable piece is [`tokenjam_fleet/otel.py`](tokenjam_fleet/otel.py) — the
one-call bootstrap that does the instrumentation. Those are **the same few lines
you drop into your own agent** to onboard.

---

## Quick start (onboarding)

### 1. Install

```bash
pip install -r requirements.txt
# or, for an editable install of the package:
pip install -e .
```

### 2. Configure

Copy the example env file and fill it in:

```bash
cp .env.example .env
```

Then edit `.env`:

- `TOKENJAM_ORG_ID` and `TOKENJAM_INGEST_KEY` — copy both from **TokenJam Cloud →
  Settings**.
- `ANTHROPIC_API_KEY` and `OPENAI_API_KEY` — your provider keys.
- `TOKENJAM_CLOUD_ENDPOINT` — leave blank to use the hosted default.

### 3. Run an agent

```bash
python -m tokenjam_fleet.agents.content_writer
```

### 4. See it in Cloud

Open **TokenJam Cloud**. The agent shows up under its `service.name`
(`content_writer`) in the **Unassigned** queue — assign it a department and its
spend rolls up there.

That's the whole onboarding loop. To instrument your *own* agent, copy the
two-import bootstrap:

```python
from tokenjam_fleet.otel import init_telemetry  # or paste otel.py into your app

init_telemetry("my_agent")   # everything after this emits gen_ai.* to Cloud
```

Under the hood the bootstrap installs [OpenLLMetry
(Traceloop)](https://github.com/traceloop/openllmetry), which patches the
Anthropic / OpenAI SDKs to emit OTel GenAI-semconv spans, and points the OTLP/HTTP
exporter at `<endpoint>/v1/traces` with the two ingest headers
(`X-TokenJam-Org` + `Authorization: Bearer <ingest key>`). No Traceloop SaaS key
is needed — the endpoint override routes OTLP to TokenJam Cloud.

---

## The fleet

Four agents, four departments, four analyzers. All run on **cheap models** on
purpose — cheap is the point.

| Agent | Dept | Model | Trips | Why |
|---|---|---|---|---|
| `content_writer` | Content | Anthropic Haiku | — (baseline) | Single-shot post writer; a healthy agent for contrast. |
| `research_assistant` | Research | oversized frontier model | **downsize** | Trivial tool-calling task (OpenAI Agents SDK) run on an oversized model. |
| `doc_summarizer` | Ops | Anthropic Haiku | **cache / reuse** | Re-sends one long, identical system prompt on every doc. |
| `ticket_classifier` | Support | Anthropic Haiku | **script** | Same `(tool, arg-shape)` call once per ticket — a deterministic-script shape. |

Run any of them the same way:

```bash
python -m tokenjam_fleet.agents.research_assistant
python -m tokenjam_fleet.agents.doc_summarizer
python -m tokenjam_fleet.agents.ticket_classifier
```

Analyzer findings are framed as **estimated recoverable**, never *guaranteed
savings* — `downsize` surfaces structural candidates to review, `script` reports a
structural shape match, and so on. TokenJam never claims a cheaper model or a
script "would have worked."

---

## Traceloop config form used

This repo uses the **kwargs form** of `Traceloop.init(...)` — passing
`api_endpoint=` and `headers=` directly — which the pinned `traceloop-sdk`
(`>=0.40`, verified on `0.62.x`) supports.

If you pin an **older** SDK that doesn't accept those kwargs, use the env-based
fallback instead: set

```bash
OTEL_EXPORTER_OTLP_ENDPOINT=<endpoint>
OTEL_EXPORTER_OTLP_HEADERS=X-TokenJam-Org=<org>,Authorization=Bearer <key>
```

and reduce the call to `Traceloop.init(app_name=..., resource_attributes=...)`.
See the comment in [`tokenjam_fleet/otel.py`](tokenjam_fleet/otel.py).

---

## Links

- **TokenJam (OSS):** https://github.com/Metabuilder-Labs/tokenjam
- **OpenLLMetry:** https://github.com/traceloop/openllmetry

## License

MIT — see [LICENSE](LICENSE).
