# Spike 0002 — Model gateway validated against Qwen (M1-06/07/08)

- **Status:** Done — live results recorded.
- **Related issues:** #27 (interface), #28 (structured output), #29 (tool calling);
  roadmap items M1-06/07/08.
- **Date:** 2026-12-18

## Purpose

Validate the provider-independent model gateway (ARCHITECTURE.md §15) against a
real local model. The owner decision is that the **interface** matters more than
any single model: we expect to test multiple models over time behind one
abstraction over OpenAI-compatible endpoints. Qwen on local Ollama is the first
concrete adapter target.

## What was validated

- A provider-neutral interface (`grail.models.ModelGateway`) with three
  capabilities: `chat`, `structured`, `tools`.
- One concrete adapter, `grail.models.OpenAICompatibleGateway`, over the OpenAI
  `/v1/chat/completions` wire format via `httpx` — no provider SDK.
- The same adapter is expected to cover remote OpenAI-compatible providers later
  by changing only `base_url` / `model` / `api_key`.

## Environment

| Item            | Value |
| --------------- | ----- |
| Runtime         | Ollama, OpenAI-compatible API at `http://127.0.0.1:11434/v1` |
| Model           | `qwen3:4b-instruct` (Qwen3 4B, Q4_K_M, context 262144) |
| Declared caps   | `tools`, `thinking`, `completion` (from `/api/tags`) |
| Driver          | `uv run python scripts/smoke_model_gateway.py` |

A second Qwen model, `qwen3:4b`, is also present and advertises the same
capabilities.

## How to reproduce

```bash
# Defaults already target local Ollama/Qwen (see .env.example).
uv run python scripts/smoke_model_gateway.py

# Point at any other OpenAI-compatible endpoint without code changes:
GRAIL_MODEL_BASE_URL=https://api.example.com/v1 \
GRAIL_MODEL_ID=some-model \
GRAIL_MODEL_API_KEY=sk-... \
uv run python scripts/smoke_model_gateway.py
```

The smoke script is deliberately **not** part of the pytest suite: live model
calls must never gate CI (ARCHITECTURE.md §19). The deterministic suite mocks the
`httpx` transport instead (`tests/test_model_gateway.py`).

## Live results

All three capabilities succeeded against `qwen3:4b-instruct`.

### Capability outcomes

| Capability          | Result | Notes |
| ------------------- | ------ | ----- |
| Chat / text (#27)   | PASS   | Returned exactly `pong` at temperature 0. |
| Structured output (#28) | PASS | Returned `{"city": "Paris", "country": "France"}`; parsed as a JSON object. |
| Tool calling (#29)  | PASS   | Chose `get_current_weather({"location": "Paris"})`; `finish_reason=tool_calls`. |

### Latency and usage (observed)

Two runs; the first includes cold model load, the second is warm. Single
request, no concurrency.

| Capability | Cold latency | Warm latency | Usage (prompt / completion / total) |
| ---------- | ------------ | ------------ | ----------------------------------- |
| chat       | 3414 ms      | 78 ms        | 13 / 2 / 15 |
| structured | 353 ms       | 180 ms       | 22 / 17 / 39 |
| tools      | 447 ms       | 233 ms       | 159 / 21 / 180 |

Cold-start dominates the first call (model load into memory); subsequent calls
are an order of magnitude faster. Usage is reported by the endpoint for all three
capabilities and flows through to `Usage` on every gateway result.

## Findings against the M1 model-research checklist (ROADMAP)

- **API compatibility:** Ollama's `/v1/chat/completions` is sufficiently
  OpenAI-compatible for chat, `response_format`, and `tools`. One adapter covers
  it and remote providers.
- **Structured output reliability:** Reliable for a simple schema at temperature
  0 in this spike. The adapter requests `response_format: json_schema`; Ollama
  honors JSON-object output. It does **not** hard-enforce the full schema, so the
  gateway always preserves `raw_content` and leaves schema validation + bounded
  retry to the application layer (ARCHITECTURE.md §9, §15.2). Broader schema
  stress-testing is future work.
- **Tool calling:** Supported. The model selected the offered tool with correct
  arguments. The gateway reports tool calls; it does not execute them.
- **Response latency:** Low once warm (tens to low hundreds of ms for small
  prompts on this host); first call pays model-load cost.
- **Usage reporting:** Present for all three capabilities.
- **Error handling:** Transport timeouts map to `ModelTimeoutError`; HTTP ≥ 400
  and transport failures to `ModelRequestError` (with `status_code`); unparseable
  or malformed bodies to `ModelResponseError`. Covered by the deterministic
  tests.
- **Context limits:** Model advertises a 262144-token context; not stress-tested
  here.
- **Concurrent execution / memory consumption / multimodal:** Not measured in
  this spike; deferred.

## Scope note

This spike seeds ARCHITECTURE.md §15 with a working interface and first adapter.
Routing (§15.3), execution budgets (§15.4), fallback (§15.5), bounded validation
retries, and the model-integration-boundary ADR (#34 / roadmap M1-13) are
deliberate follow-ups and are **not** implemented here.
