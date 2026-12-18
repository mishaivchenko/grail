# Spike: OLX retrieval feasibility (Critical access risk)

- **Status:** Findings recorded — decision taken (robots-permitted public access, ToS/anti-bot risk accepted)
- **Date:** 2026-12-17
- **Tracks:** GitHub issue #11; ROADMAP §30 Critical risk ("No viable marketplace data access"); ADR-0005 validation
- **Verdict:** Technically demonstrated. Retrieval proceeds on the **robots-permitted public-access path**, with the OLX ToS / anti-bot risk accepted explicitly (see Decision). Seed adapter built: `src/grail/adapters/olx/`.

## Research Question

Can real OLX (Ukraine) listings be retrieved by a **permitted, maintainable** method, yielding a
**stable listing identifier**, price/currency, and an **availability signal** captured at a known
time?

## Summary verdict

| Dimension | Result |
|---|---|
| **Technical retrieval** | ✅ Demonstrated. A single unauthenticated HTTPS GET of a listing page yields all required facts via embedded `schema.org` JSON-LD. |
| **Stable identifier** | ✅ `sku` (numeric listing id) is stable across re-fetches and matches the canonical URL. |
| **Price + currency** | ✅ `price` + `priceCurrency` (UAH) in JSON-LD `Offer`. |
| **Availability signal** | ✅ Distinguishable from "page loaded": active → `HTTP 200` + `availability: InStock`; removed → `HTTP 404` with no `Offer`. (Live active→sold transition not yet observed — see gaps.) |
| **Permission** | ❌ **Blocking.** OLX ToS explicitly prohibits automated aggregation/processing of site data without written consent. robots.txt permission does not override this. |
| **Maintainability** | ⚠️ Works at trivial volume today; OLX runs anti-bot (DataDome; HTTP 403 / "suspicious activity") that escalates with volume → ongoing arms-race cost. |

Per ADR-0005 reconsideration criteria, a source that cannot be retrieved **in a permitted,
maintainable way** is a trigger to revisit product shape — not to engineer around the restriction.

## Context

Grail's headline value is fresh, **verified** opportunities. ADR-0005 (Accepted) establishes that
deterministic adapters — not a language model — acquire listing facts. OLX (Ukraine) is the chosen
first source (PRODUCT_VISION §9). This spike gates the project's single **Critical** risk: if no
source can be read in a permitted/maintainable way, the product shape must change before building
the M3/M4 pipeline.

## Alternatives investigated

### A. Official OLX Partner API — ❌ wrong side of the marketplace
OLX Group runs a country-scoped **Partner API v2** (`www.olx.ua/api/partner`, OAuth via
`/api/open/oauth/token`), covering **a seller's own adverts**, chat threads, categories, locations,
packets, paid features. It is a **write/seller-side** API for advertisers managing their own
listings — it does **not** expose buyer-side search or read access to the general listing corpus.
Access is also gated by manual partner approval, not self-serve. **Does not serve Grail's retrieval
use case.**

### B. Public HTTP + embedded structured data — ✅ technically viable, ❌ not permitted
- **robots.txt** (`www.olx.ua/robots.txt`): `Allow: /`. Category pages (`/elektronika/…/`) and
  listing detail pages (`/d/uk/obyavlenie/…-ID<code>.html`) are **not** disallowed.
  **Disallowed:** `*/search/`, `/*?q=`, `/*&q=` (⇒ **keyword search is off-limits to crawlers**),
  plus `*/api/v1/…`, `/api/open/oauth/token/`, `*/ajax/`, `*/i2/*`.
- **Sitemaps** (`/sitemap.xml` → `-categories`, `-locations`, `-top-categories-in-top-locations`):
  a nested index of **category/location browse pages only** — no per-listing URLs. Enumeration must
  go through category pages, not a listing feed, and not keyword search.
- **Listing facts**: each listing page embeds one `<script type="application/ld+json">` block of
  `@type: Product` with a nested `Offer` — a stable, standards-based contract (far less fragile than
  scraping CSS/`data-testid`). A richer `window.__PRERENDERED_STATE__` blob is also present as a
  fallback for seller/params/timestamps.

### C. Bounded browser automation (Playwright) — not needed for retrieval
HTTP + JSON-LD already yields every required field without JS execution. Playwright would only raise
the anti-bot profile and cost. Not pursued.

## Evidence (captured 2026-12-17, low-volume, single-threaded, browser UA)

Representative listing: `…/obyavlenie/…-ID11NyQS.html` (Lenovo gaming laptop, Тернопіль).

JSON-LD `Offer` (verbatim fields):
```json
{
  "@type": "Product",
  "name": "Lenovo (16GB+RTX 3050TI+R5 5600H+SSD 512GB+120Hz) ігровий ноутбук",
  "sku": "942721214",
  "category": "https://www.olx.ua/elektronika/noutbuki-i-aksesuary/noutbuki/",
  "url": "https://www.olx.ua/d/uk/obyavlenie/…-ID11NyQS.html",
  "offers": {
    "@type": "Offer",
    "price": 28000,
    "priceCurrency": "UAH",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/UsedCondition",
    "areaServed": { "@type": "City", "name": "Тернопіль" }
  }
}
```

Field capability vs. required observation (DOMAIN_MODEL §8.3):

| Required field | Source | Observed |
|---|---|---|
| Stable external id | JSON-LD `sku` (= canonical listing id) | `942721214` |
| Canonical URL | JSON-LD `url` | ✅ |
| Price + currency | `offers.price` / `priceCurrency` | `28000` / `UAH` |
| Condition | `offers.itemCondition` | `UsedCondition` |
| Title / description | `name` / `description` | ✅ |
| Images | `image[]` | ✅ (5) |
| Location | `offers.areaServed.name` | `Тернопіль` |
| Availability signal | `offers.availability` + HTTP status | `InStock` / 200 |
| Observation time | capture timestamp (ours) | ✅ |

Three experiments from issue #11:
1. **Representative query** → used a **category page** (keyword `q=` search is robots-disallowed):
   `/uk/elektronika/noutbuki-i-aksesuary/` → `HTTP 200`, 20 distinct listing URLs, each with an
   `ID<code>` in the path.
2. **Single listing detail** → `HTTP 200`, JSON-LD parsed cleanly (above).
3. **Identifier stability + availability transition** → re-fetch returned identical `sku`, `price`,
   `availability`. Removed-listing probe (fabricated id) → **`HTTP 404`, no `Offer`** — a real
   availability signal, not merely "the page loaded".

Anti-bot: no DataDome/403 challenge encountered for category + listing fetches at this (trivial)
volume with a browser User-Agent.

## Permission analysis (the decisive dimension)

- **robots.txt** permits the category/listing paths used above.
- **OLX.ua Terms of Service (Правила сервісу, чинні з 20.12.24)** separately and **explicitly
  prohibit** automated aggregation and processing of site data without written consent, asserting
  intellectual-property and database rights over the content. robots.txt does **not** override a
  contractual ToS prohibition.
- **Technical enforcement** exists (DataDome; HTTP 403 / "зафіксована підозліва активність") and
  escalates with volume — consistent with the ToS stance.
- The only route that is unambiguously **permitted** is **written consent / a data-sharing
  agreement with OLX**, and the existing Partner API does not cover buyer-side read/search.

**Conclusion:** retrieval is *technically* easy and *not* permitted as-is. The research question's
**permitted/maintainable** bar is **not met** by unauthorized HTTP scraping.

## Decision (2026-12-17)

Proceed on the **robots-permitted public-access path**: retrieve only pages `robots.txt`
permits (category + listing detail), never `*/search/` or `q=` keyword search, at bounded
volume with a per-request delay. The **OLX ToS restriction and anti-bot fragility are
accepted explicitly** as known risks rather than treated as a hard blocker. This is one of
the three forks this note surfaced (the conservative alternatives — seek OLX written
consent, or reconsider the source mix per ADR-0005 — remain open fallbacks if access
degrades).

Acted on immediately: a production-quality seed adapter was built accordingly —
`src/grail/adapters/olx/` (`models`, `parser`, `client`) with fixture-based contract tests
in `tests/adapters/olx/`. The client enforces the robots posture in code (refuses `q=` /
`*/search/` / `/api/`) and throttles requests.

## Recommendation

1. **Keep retrieval bounded and robots-compliant.** The in-code guard + rate-limit are the
   mitigations; do not add keyword-search crawling or high-concurrency fetching.
2. **Classify failures.** Distinguish *blocked access* (HTTP 403 / anti-bot) from genuine
   *unavailability* (404 → `REMOVED`) so the Critical risk stays observable in operation,
   per ADR-0005's failure-classification mitigation.
3. **Hold the fallbacks ready.** If anti-bot blocking escalates, revisit the conservative
   forks (OLX written consent; source-mix reconsideration per ADR-0005) — this note's
   evidence supports either.
4. **Record the access decision in an ADR** (proposed ADR-0006) so the robots-vs-ToS
   trade-off is explicit and revisitable.

## Remaining risks & gaps

- **Permission is unresolved** — the Critical risk is *characterised*, not *closed*.
- **Live active→sold transition not yet observed** — only active→removed (404). The `availability`
  field can in principle carry non-`InStock` states; confirm by observing a real listing over time.
- **Anti-bot fragility at scale** — current low-volume success does not predict sustained access;
  DataDome/403 cost is unquantified.
- **Fixtures are trimmed, not full pages** — `tests/adapters/olx/fixtures/` holds a minimal
  representative listing (real JSON-LD block only) plus a removed-page stub, enough for contract
  tests without copying full page bodies.

## Follow-up issues / ADR

- **Decision needed (this note's blocker):** choose the permission path — (a) seek OLX written
  consent/agreement, (b) reframe sources per ADR-0005 reconsideration, or (c) proceed with
  robots-permitted public access accepting the ToS/anti-bot risk explicitly.
- **Proposed ADR-0006:** "Permitted marketplace access strategy" — records the chosen path and the
  robots-vs-ToS tension.
- **M1 impact:** M1-01 ("Research permitted OLX data access methods") is addressed by this note;
  M1 cannot assume an OLX adapter is buildable until the permission decision lands.

## Completion criteria (issue #11)

- [x] Research question answered with evidence.
- [x] Access method identified **and its permission absence documented as a blocking product risk**.
- [x] Stable identifier + price + availability signal demonstrated.
- [x] Recommendation recorded; remaining uncertainty explicit.

## Listing identity & availability (M1-05 / #26)

This section records the identity and availability findings from issue #26 (M1-05,
"Investigate listing identity and availability signals"), now that the seed adapter is
the durable M1 deliverable (#22).

### Stable identity = (source, decimal sku)

The stable key for an OLX listing is the pair **(`source`, decimal `sku`)** — e.g.
`("olx", "942721214")`. The `sku` is OLX's numeric listing id; it is stable across
re-fetches and is what `parse_listing` emits as `external_id` from the JSON-LD `Product`.

- **The URL id-code is a base62 encoding of the same number.** A detail URL ends in
  `…-ID<code>.html` where `<code>` is the `sku` encoded in base62 over the alphabet
  `0123456789abc…xyzABC…XYZ` (digits, then lowercase, then uppercase). For the sample
  listing, `base62("11NyQS") == 942721214`. So the URL id-code and the JSON-LD `sku` are
  **the same identity in two representations**, not two different ids.
- **Identity bug found and fixed (#26).** The active-page path keyed on the decimal `sku`,
  but the removed-page (404) fallback — which has no JSON-LD to read — returned the *raw*
  URL code (`"ID11NyQS"`). The same listing therefore got two different `external_id`
  strings depending on whether it was observed active or removed, breaking deduplication
  and availability history across observations. The fix base62-decodes the URL id-code in
  the removed-page fallback (`_external_id_from_url` in `client.py`) so **both paths yield
  the decimal `sku`**. A focused test
  (`test_active_and_removed_observations_share_one_external_id`) proves active and removed
  observations of the same listing share one `external_id`.

### Availability states observed

Availability is derived from **both** the HTTP status and the JSON-LD `Offer`, so it is
distinguishable from "the page merely loaded":

| Observed state | Signal | Adapter result |
|---|---|---|
| **Available** | `HTTP 200` + `Offer.availability == schema.org/InStock` | `Availability.IN_STOCK` |
| **Removed** | `HTTP 404`, no `Product`/`Offer` on the page | `Availability.REMOVED` |

The `schema.org` → enum mapping also covers `OutOfStock` / `SoldOut` → `OUT_OF_STOCK` and
`Discontinued` → `REMOVED`, but see the open gap below on which of these appear in practice.

### Open gaps

- **Active→Sold never observed on real data.** Only the active→removed (`404`) transition
  was observed live. A listing marked sold-but-still-present (an `Offer` carrying a
  non-`InStock` availability such as `SoldOut`) has **not** been seen on a real OLX page;
  the mapping exists defensively but is unconfirmed. Confirm by watching a real listing
  through a sale over time before relying on a distinct "sold" state.
- **403 / anti-bot is access-denied, not availability.** A DataDome / `HTTP 403`
  ("suspicious activity") response is **blocked access**, which must be classified as
  `UNKNOWN` (verification failed) — **never** as `REMOVED` or any availability state. Per
  ADR-0005's failure-classification mitigation, blocked access and genuine unavailability
  must stay distinct so the Critical access risk remains observable in operation.
