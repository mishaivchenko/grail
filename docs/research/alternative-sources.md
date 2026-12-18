# Alternative Marketplace and Retailer Sources

| Metadata | Value |
| --- | --- |
| Issue | [#24](https://github.com/mishaivchenko/grail/issues/24) — Research alternative marketplace and retailer sources (M1-03) |
| Milestone | M1 — Feasibility and Technical Research |
| Evaluated against | [ROADMAP.md](../ROADMAP.md) §6 "Marketplace Research Requirements" |
| Related | [ADR-0005](../adr/0005-marketplace-data-acquisition.md), [capability matrix](source-capability-matrix.md), [#22](https://github.com/mishaivchenko/grail/issues/22) (OLX), [#23](https://github.com/mishaivchenko/grail/issues/23) (Shafa), [#26](https://github.com/mishaivchenko/grail/issues/26) (identity/availability) |
| Outcome | Two cleanly-permitted buyer-side routes identified; the strongest thematic fits are blocked |

## 1. Purpose

This note surveys marketplace and retailer sources **beyond OLX and Shafa**, so that the initial
source choice (#33 / ADR-0006) and later expansion are informed by more than one option. It reduces
the Critical marketplace-access risk (ROADMAP §30) by establishing where permitted, maintainable
buyer-side access actually exists.

Scope is deliberately a *lightweight* assessment per source (ROADMAP §6), not a deep per-source
spike; sources worth deeper investigation are flagged for follow-up issues. Consistent with
[ADR-0005](../adr/0005-marketplace-data-acquisition.md), the test is whether a source offers a
**permitted** path to listing facts (identity, price, availability) via a deterministic adapter —
not whether its pages are technically reachable.

Third-party scraping intermediaries (e.g. Apify, parse.bot) are **out of scope**: they do not
change a source's own permission posture and are not a durable basis for the product.

## 2. Assessment method

Each source is placed in one of three tiers:

- **Viable** — a permitted buyer-side access path exists (official API or self-published feed) that
  can yield identity, price, and availability.
- **Conditional** — permitted access exists but with material limits (geography, coverage,
  freshness, or auth friction) that constrain usefulness.
- **Blocked** — no permitted buyer-side API, and anti-scraping / ToS posture that prohibits
  automated collection.

## 3. Ranked shortlist

### 3.1 Viable

**eBay — Browse API.** eBay publishes an official, documented **Browse API** with a **free tier**
and application authentication (OAuth). It supports keyword search, item detail, price, and an
availability/quantity signal, with stable item identifiers and pagination — and a **USED condition
filter** that fits Grail's second-hand focus (PRODUCT_VISION §4.1). This is the cleanest permitted
buyer-side route found. Limit: eBay's catalogue skews international and delivery-to-Ukraine varies,
so it serves cross-border discovery rather than the local Ukrainian market.

**Self-published UA retail feeds (YML / XML).** Major Ukrainian retail platforms (Rozetka, Prom,
Epicentr and sellers on them) publish **YML / XML product feeds** intended for price aggregators
and ads. These are *self-published for machine consumption*, so consuming them is a permitted,
low-maintenance route to product title, price, availability, and a stable SKU/offer id. Limit:
feeds describe **new retail stock**, not second-hand listings, and feed availability/coverage
varies by merchant; they suit requirement-based and price-monitoring scenarios (PRODUCT_VISION
scenarios B and D) more than second-hand deal hunting.

### 3.2 Conditional

The two viable routes above are themselves conditional on scope: eBay on geography/delivery, and UA
retail feeds on their new-stock, per-merchant nature. No additional distinct source cleared the bar
for a separate conditional entry at this survey's depth; promote one to a dedicated spike if a
concrete need appears.

### 3.3 Blocked

| Source | Why blocked |
| --- | --- |
| Vinted | No buyer-facing public API; ToS and anti-scraping measures prohibit automated collection. |
| Grailed | No buyer-facing public API; anti-scraping ToS. |
| Kleinanzeigen (DE) | No buyer-facing public API; anti-scraping ToS. |
| Facebook Marketplace | No neutral buyer API; platform ToS and technical controls prohibit automated collection. |

**The central tension:** the best *thematic* fits for Grail's audience — second-hand enthusiast and
"buy it for life" platforms such as Vinted, Grailed, and Kleinanzeigen — are precisely the ones that
are **blocked**. The cleanly-permitted routes (eBay, UA retail feeds) are a weaker thematic match
(cross-border, or new retail stock). This is why OLX — permitted listing pages with usable JSON-LD,
in the target Ukrainian market — remains the pragmatic initial choice despite its own accepted ToS
risk (see the [matrix](source-capability-matrix.md) and #33 / ADR-0006).

## 4. Research-requirements assessment (ROADMAP §6)

| Source | Access method | Search | Identifiers | Price | Availability | Auth | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| eBay | Browse API (free tier) | Yes (USED filter) | Stable item id | Yes | Quantity/status | OAuth (app) | **Viable** |
| UA retail feeds | Self-published YML/XML | Feed-scoped | SKU / offer id | Yes | In-feed | Usually none | **Viable** (new stock) |
| Vinted | None permitted | — | — | — | — | — | **Blocked** |
| Grailed | None permitted | — | — | — | — | — | **Blocked** |
| Kleinanzeigen | None permitted | — | — | — | — | — | **Blocked** |
| Facebook Marketplace | None permitted | — | — | — | — | — | **Blocked** |

## 5. Recommendations and follow-ups

- Keep **OLX** as the initial source (#33 / ADR-0006); its posture and prototype are documented in
  [#22](https://github.com/mishaivchenko/grail/issues/22) and the [matrix](source-capability-matrix.md).
- Treat **eBay Browse API** and **UA retail YML/XML feeds** as the primary expansion candidates;
  promote either to a dedicated spike when a concrete cross-border or price-monitoring need appears.
- Do **not** pursue Vinted / Grailed / Kleinanzeigen / Facebook Marketplace unless they publish a
  permitted buyer API; re-check posture before any reconsideration.
- Third-party scrapers remain out of scope as a durable access basis.

## 6. Remaining uncertainty

- API terms and free-tier quotas (eBay) and feed coverage/freshness (UA retailers) can change and
  should be re-verified at integration time.
- Per-merchant UA feed availability was assessed at platform level, not merchant-by-merchant.

## References

- [ROADMAP.md](../ROADMAP.md) §6 (research requirements), §30 (access risk)
- [PRODUCT_VISION.md](../PRODUCT_VISION.md) §4.1 (initial user), §9 (market coverage), §10 (scenarios)
- [ADR-0005](../adr/0005-marketplace-data-acquisition.md) — deterministic adapters acquire listing facts
- [source-capability-matrix.md](source-capability-matrix.md) — comparative matrix (#25)
- [shafa-access-methods.md](shafa-access-methods.md) — Shafa access note (#23)
