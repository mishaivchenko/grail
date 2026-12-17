# ADR-0005: Marketplace data acquisition — deterministic adapters, not model-as-retriever

- **Status:** Accepted
- **Date:** 2026-12-17

## Context

Grail's core value is presenting a small number of **fresh, verified** marketplace opportunities.
This forces an early decision: *what component actually retrieves listings* from sources such as
OLX and Shafa?

One tempting approach is to let a language model (with web search or browsing) find listings
directly — the way one might ask a general chat assistant "find me listings for X". Observed
behavior of that approach is that it returns stale or hallucinated listings, lacks stable listing
identifiers, and cannot establish real availability at a known time. That failure is **structural**,
not a prompt or harness problem: a model answers from its training or index, one step removed from
the live source.

This decision determines the boundary between deterministic software and language models for data
acquisition, and gates the Critical risk of whether any source can be accessed in a permitted,
reliable way.

## Decision drivers

- Freshness and verifiable availability captured at a known observation time.
- Stable listing identity, required for deduplication and historical observations.
- Cost and reproducibility (no per-listing model inference to fetch facts).
- Provider independence and a clean trust boundary (external content is untrusted data, not
  instructions — relevant to prompt injection).
- The project's Deterministic-First principle: use models only for genuine ambiguity.

## Considered alternatives

### A. Deterministic adapters retrieve; models only interpret (chosen)

Source-specific adapters (official API/HTTP where available, otherwise bounded Playwright) perform
all retrieval and emit normalized observations with a stable external identity, price and currency,
and an availability signal captured at a known time. Language models never retrieve; they operate
only on already-retrieved data — turning an intent into search queries, identifying products from
messy descriptions, assessing deals — always behind validation.

### B. Model-as-retriever with a validation harness

A model with web search finds listings; deterministic code validates and deduplicates afterward.
Fast to prototype, but inherits the structural staleness, unstable identity, and absent real
availability described above — defeating Grail's core value propositions. Rejected.

### C. Hybrid where the model both retrieves and interprets

Carries the same retrieval weaknesses as B while blurring the trust boundary. Rejected.

## Decision

Deterministic, source-specific **adapters perform all marketplace retrieval** and produce
normalized, typed observations with stable external identity, price, and availability at a known
observation time. **Language models are never the retriever**; they act only on data already
retrieved by adapters, behind explicit output validation.

## Rationale

The facts that make a recommendation trustworthy — price, availability, direct URL, stable
identity, observation time — must come from a real fetch of the source, not a model's memory. The
staleness of model-as-retriever cannot be engineered away by a harness, so it is unacceptable for a
product whose headline value is verified freshness. Keeping adapters and the model gateway separate
makes the model's role (interpretation) independently replaceable and testable, and keeps external
content on the untrusted-data side of the trust boundary.

## Positive consequences

- Fresh, verifiable facts with observation time; real availability states.
- Stable listing identity → working deduplication and historical observations.
- Lower cost and reproducible retrieval (no model call to fetch).
- Clean separation: external content is data; models interpret it behind validation.

## Negative consequences

- Source-specific adapters must be built and maintained, and are exposed to anti-bot measures,
  Terms-of-Service limits, and markup changes — **this is the project's Critical risk**. Mitigated
  by: an early OLX retrieval spike that must prove a permitted, reliable path **before** investing
  in the pipeline; explicit per-source capability declarations; and failure classification that
  distinguishes blocked access from genuine unavailability.

## Validation

An OLX retrieval spike (immediately after a thin M0) demonstrates retrieval of real listings with
stable identifiers, prices, and an availability signal through a permitted, maintainable method.
Adapter behavior is then covered by fixture-based contract tests.

## Reconsideration criteria

If no source can be retrieved deterministically in a permitted, maintainable way, revisit the
**product shape** (sources, categories, or value proposition) — not the retrieval mechanism.
Model-assisted *discovery of what to search for* remains valid; model-as-retriever of listing facts
does not.

## References

- [docs/ARCHITECTURE.md](../ARCHITECTURE.md) — §3.2 Deterministic First, §16 Marketplace Integration
- [docs/PRODUCT_VISION.md](../PRODUCT_VISION.md) — §7.6 Marketplace Intelligence, §7.9 Availability Verification
- [docs/DOMAIN_MODEL.md](../DOMAIN_MODEL.md) — §8 Marketplace Intelligence
- [docs/ROADMAP.md](../ROADMAP.md) — M1 Feasibility, M3 Deterministic Pipeline, M4 Marketplace Integration
- [ADR-0001](0001-primary-language.md) — Python ecosystem for adapters and model interpretation
