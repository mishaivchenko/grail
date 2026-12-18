# Marketplace Source Capability Matrix

| Metadata | Value |
| --- | --- |
| Issue | [#25](https://github.com/mishaivchenko/grail/issues/25) — Define marketplace source capability matrix (M1-04) |
| Milestone | M1 — Feasibility and Technical Research |
| Columns derived from | [ROADMAP.md](../ROADMAP.md) §6 "Marketplace Research Requirements" |
| Consolidates | [#22](https://github.com/mishaivchenko/grail/issues/22) (OLX), [#23](https://github.com/mishaivchenko/grail/issues/23) (Shafa), [#24](https://github.com/mishaivchenko/grail/issues/24) (alternatives), [#26](https://github.com/mishaivchenko/grail/issues/26) (identity/availability) |
| Related | [ADR-0005](../adr/0005-marketplace-data-acquisition.md); feeds [#33](https://github.com/mishaivchenko/grail/issues/33) / ADR-0009 (initial integration) |

## 1. Purpose and the selected source

This matrix consolidates the M1 source research into one comparable view so the initial
marketplace-integration decision (#33 / ADR-0009) can be made on evidence, as required by
ROADMAP §6.

**OLX is the selected initial source.** It is the only surveyed source that combines the target
Ukrainian market (PRODUCT_VISION §9), robots-permitted listing pages with usable embedded
structured data (JSON-LD), stable per-listing identifiers, price, and an availability signal — and
a working retrieval prototype already exists (#22, building on the closed spike #11). OLX's ToS
prohibits aggregation; **that risk is explicitly accepted** for the initial single-operator release
(ROADMAP §33) and is recorded in #33 / ADR-0009. The other rows exist to show *why* OLX is the
pragmatic choice and to inform later expansion, not to reopen the decision.

Per [ADR-0005](../adr/0005-marketplace-data-acquisition.md), deterministic adapters acquire listing
facts; a language model is never the retriever. Per ROADMAP §6, public reachability is **not**
treated as permission — every row reflects each source's own published posture (robots / ToS / API
terms).

## 2. Capability matrix

Columns are the ROADMAP §6 research requirements. Blocked rows are marked **BLOCKED** and dashed;
`—` means "not available / not applicable by permitted means".

| Source | Permitted access method | APIs / feeds / notifications | Search | Listing identifiers | Listing detail | Price | Availability | Pagination | Rate limits | Authentication | Maintenance cost | Operational restrictions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **OLX** *(selected)* | Robots-permitted listing/search pages; JSON-LD in page | No public buyer API (Partner API is seller-only); no feed | Yes — permitted listing/search pages | Stable numeric listing id | Yes (permitted) | Yes (amount + currency) | Yes — active vs removed/sold signal | Yes (paged listing results) | No published API limits; self-throttle required | None for public pages | Medium — HTML/JSON-LD markup drift; prototype exists (#22) | **ToS prohibits aggregation (risk accepted, #33)**; respect robots + polite rate |
| **Shafa** | Sitemaps only (discovery URLs); search + detail disallowed | No public buyer API; no price/availability feed | **No** — `*search_text*` disallowed | Stable numeric id in `/item/<id>-slug` URL | **No** — `*/items/*` disallowed | — (on disallowed detail pages) | — (sitemaps carry none) | — (no permitted search path) | Sitemap polling only | None (sitemaps) | Low path to maintain, but no usable data path | Robots disallows search + detail; Оферта (eff. 2026-12-01) §6.2 limits use to in-service functionality |
| **eBay** | Official **Browse API**, free tier | Browse API; no push notifications in free scope | Yes — keyword + **USED filter** | Stable item id | Yes | Yes | Quantity / item status | Yes (API paging) | API-tier quotas (free tier limited) | OAuth (application) | Low–medium — stable documented API | Catalogue skews international; delivery to UA varies |
| **UA retail feeds** (Rozetka / Prom / Epicentr) | Self-published **YML / XML** product feeds | Product feeds (for aggregators/ads); no notifications | Feed-scoped (no live query) | SKU / offer id | Feed fields | Yes | In-feed availability flag | Feed structure (not query paging) | Polling cadence per feed | Usually none | Low — stable feed formats | **New retail stock only** (not second-hand); coverage varies per merchant |
| **Vinted** | None permitted | No buyer-facing public API | — | — | — | — | — | — | — | — | — | **BLOCKED** — no buyer API; anti-scraping ToS |
| **Grailed** | None permitted | No buyer-facing public API | — | — | — | — | — | — | — | — | — | **BLOCKED** — no buyer API; anti-scraping ToS |
| **Kleinanzeigen (DE)** | None permitted | No buyer-facing public API | — | — | — | — | — | — | — | — | — | **BLOCKED** — no buyer API; anti-scraping ToS |
| **Facebook Marketplace** | None permitted | No neutral buyer API | — | — | — | — | — | — | — | — | — | **BLOCKED** — platform ToS + technical controls prohibit automated collection |

## 3. Reading the matrix

- **OLX** is the only row that satisfies every acquisition fact ADR-0005 requires — stable identity,
  price, and an availability signal — *by a permitted method* **and** sits in the target market. Its
  one material cost is the accepted ToS/aggregation risk.
- **Shafa** looks superficially similar but fails on access: the paths carrying search and detail are
  robots-disallowed, leaving only discovery URLs. It is held as a **contingent** source (#23).
- **eBay** and **UA retail feeds** are the cleanly-permitted expansion candidates (#24), but each is
  off-centre for the core use case — eBay is cross-border, feeds are new retail stock.
- The **blocked C2C set** (Vinted / Grailed / Kleinanzeigen / Facebook Marketplace) is the best
  *thematic* match for the audience yet offers no permitted buyer-side route; pursuing it would
  require circumventing access controls, which is out of scope (ROADMAP M4 "Out of Scope").

This is the evidence behind selecting OLX first and deferring the rest: the permitted options are
off-centre, and the on-centre options are not permitted.

## 4. Gaps and unknowns

- OLX has no published API rate limit; a safe self-throttling cadence must be determined empirically
  during the adapter work (M4) — see also availability-signal validation in #26.
- eBay free-tier quotas and UA feed coverage/freshness can change; re-verify at integration time.
- Blocked-row postures can change if a source publishes a buyer API; re-check before reconsidering.

## References

- [ROADMAP.md](../ROADMAP.md) §6 (research requirements), §9/§33 (OLX as v1 source), §30 (access risk)
- [PRODUCT_VISION.md](../PRODUCT_VISION.md) §9 (market coverage)
- [ADR-0005](../adr/0005-marketplace-data-acquisition.md) — deterministic adapters acquire listing facts
- [shafa-access-methods.md](shafa-access-methods.md) — Shafa access note (#23)
- [alternative-sources.md](alternative-sources.md) — alternative-source survey (#24)
- [#22](https://github.com/mishaivchenko/grail/issues/22) (OLX), [#26](https://github.com/mishaivchenko/grail/issues/26) (identity/availability), [#33](https://github.com/mishaivchenko/grail/issues/33) / ADR-0009 (initial integration)
