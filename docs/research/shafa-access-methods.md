# Shafa — Permitted Data Access Methods

| Metadata | Value |
| --- | --- |
| Issue | [#23](https://github.com/mishaivchenko/grail/issues/23) — Research permitted Shafa data access methods (M1-02) |
| Milestone | M1 — Feasibility and Technical Research |
| Evaluated against | [ROADMAP.md](../ROADMAP.md) §6 "Marketplace Research Requirements" |
| Related | [ADR-0005](../adr/0005-marketplace-data-acquisition.md), [capability matrix](source-capability-matrix.md), [#22](https://github.com/mishaivchenko/grail/issues/22) (OLX), [#24](https://github.com/mishaivchenko/grail/issues/24) (alternatives), [#26](https://github.com/mishaivchenko/grail/issues/26) (identity/availability) |
| Verdict | **Contingent** — worse access posture than OLX; not recommended as an initial source |

## 1. Purpose

This note records the permitted methods for accessing Shafa (`shafa.ua`) listing data and
evaluates them against the research requirements in ROADMAP §6. It supports the comparative
[source-capability matrix](source-capability-matrix.md) (#25) and, by extension, the initial
marketplace-integration decision (#33 / ADR-0009).

Per [ADR-0005](../adr/0005-marketplace-data-acquisition.md), deterministic adapters — not a
language model — acquire listing facts. The question here is narrow: *can Shafa be accessed by a
permitted, maintainable method that yields stable identity, price, and an availability signal?*
ROADMAP §6 is explicit that public accessibility does not automatically permit automated
collection, so the posture is assessed from Shafa's own published signals (`robots.txt` and the
public offer / Оферта), not from what is technically reachable.

## 2. Access methods investigated

| Method | Available? | Notes |
| --- | --- | --- |
| Official public API | **No** | No documented public buyer-facing API for listing/search data. |
| Partner / seller API | Not applicable to buyer-side acquisition | Any merchant integrations are seller-oriented and do not provide neutral read access to the catalogue. |
| XML sitemaps | **Yes (only sanctioned structured access)** | Referenced from `robots.txt`; expose discovery URLs only. |
| Robots-permitted HTML pages | **Partial — the useful paths are disallowed** | Search and item-detail paths are explicitly disallowed (see §3). |
| Structured data in pages (JSON-LD / microdata) | Not usable | Reaching it requires fetching disallowed detail pages. |

### 2.1 XML sitemaps — the only robots-sanctioned structured access

The sitemaps are the sole structured, robots-sanctioned entry point. They provide **discovery
URLs only** — a crawlable index of listing and category URLs — and carry **no price, condition,
or availability** information. A sitemap tells you a URL exists; it does not tell you whether the
item is still for sale or at what price. On its own this satisfies none of the acquisition facts
ADR-0005 requires (stable identity is derivable from the URL, but price and availability are not).

## 3. Robots posture

Shafa's `robots.txt` **disallows the paths that matter for acquisition**:

- `*search_text*` — search result pages are disallowed, so query-driven discovery by permitted
  means is not available.
- `*/items/*` — item-detail pages are disallowed, so the per-listing price, condition, and
  availability cannot be fetched by a robots-respecting client.

The combination is decisive: the two capabilities Grail needs most from a source — **search** and
**listing detail** — are both on the disallowed side of `robots.txt`, leaving only the
discovery-only sitemaps as sanctioned access.

## 4. Terms-of-service posture

Shafa's public offer (Оферта, effective **01.12.2026**) constrains use of the service. Clause
**6.2** limits use to activities **"within the Service's functionality"** ("у межах функціоналу
Сервісу") — i.e. the intended buyer/seller interface — which does not contemplate automated
third-party data collection or aggregation. Combined with the robots disallows in §3, the ToS
posture reinforces that automated acquisition of search and detail data is not a permitted use.

Consistent with ROADMAP §6, Shafa's partial public reachability is **not** treated as permission.

## 5. Research-requirements assessment (ROADMAP §6)

| Requirement | Finding for Shafa |
| --- | --- |
| Permitted access method | Sitemaps only (discovery URLs); search + detail disallowed by robots. |
| APIs / feeds / notifications | No public buyer API; no price/availability feed; no notifications. |
| Search capabilities | **Not permitted** — `*search_text*` disallowed. |
| Listing identifiers | **Stable** — listing URL `/item/<numeric_id>-slug`; the numeric id is a stable per-listing identifier derivable from the sitemap URL without fetching the (disallowed) detail page. |
| Listing detail availability | **Not permitted** — `*/items/*` disallowed. |
| Price information | Not available by permitted means (lives on disallowed detail pages). |
| Availability signals | Not available by permitted means; sitemaps carry none. |
| Pagination | N/A for a permitted search path (search disallowed). |
| Rate limits | No documented API rate limits; sitemap polling only. |
| Authentication | None required for sitemaps; not relevant given no permitted data path. |
| Expected maintenance cost | Not meaningfully assessable — there is no permitted data path to maintain. |
| Operational restrictions | Robots disallows search and detail; Оферта §6.2 limits use to in-service functionality. |

## 6. Verdict

**Contingent — not a viable initial source, and a worse posture than OLX.** The only
robots-sanctioned structured access (XML sitemaps) yields discovery URLs with no price or
availability, and the two capabilities Grail actually needs — **search** (`*search_text*`) and
**listing detail** (`*/items/*`) — are both explicitly disallowed by `robots.txt`, with the
Оферта (§6.2) limiting use to in-service functionality. By contrast OLX permits listing pages with
usable JSON-LD (see [#22](https://github.com/mishaivchenko/grail/issues/22) and the
[matrix](source-capability-matrix.md)).

Shafa should therefore be held as a **contingent / future** source: revisit only if Shafa
publishes a permitted buyer API or relaxes its robots posture, or if the product's source
requirements change. This is an evidence-supported negative result, which ROADMAP §22 recognises as
a valid spike outcome.

## 7. Remaining uncertainty

- `robots.txt` and the Оферта can change; the disallows and clause 6.2 should be re-checked before
  any future reconsideration.
- No permitted fixtures were captured, because no permitted search/detail data path exists; this is
  the expected consequence of the negative verdict rather than a gap to be filled.

## References

- [ROADMAP.md](../ROADMAP.md) §6 (Marketplace Research Requirements), §22 (spike outcomes may be negative), §30 (access risk)
- [ADR-0005](../adr/0005-marketplace-data-acquisition.md) — deterministic adapters acquire listing facts
- [source-capability-matrix.md](source-capability-matrix.md) — comparative matrix (#25)
- [alternative-sources.md](alternative-sources.md) — alternative-source survey (#24)
- Shafa `robots.txt`; Shafa public offer (Оферта), effective 2026-12-01, clause 6.2
