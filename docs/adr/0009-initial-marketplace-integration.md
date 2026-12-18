# ADR-0009: Initial marketplace integration — OLX via permitted public listing pages, ToS risk accepted

- **Status:** Accepted
- **Date:** 2026-12-18

## Context

[ADR-0005](0005-marketplace-data-acquisition.md) established that deterministic, source-specific
adapters perform all retrieval, and that whether *any* source can be accessed in a permitted,
reliable way is the project's Critical risk ([ROADMAP](../ROADMAP.md) §30, "No viable marketplace
data access"). That ADR deliberately did not pick a first source. This decision does: it selects the
**initial** marketplace to integrate and fixes the concrete access envelope for it.

M1 feasibility research produced the inputs. OLX.ua was investigated (#22) alongside Shafa (#23) and
alternative marketplace and retailer sources (#24), evaluated against the marketplace research
requirements (permitted access, identifiers, detail availability, price, availability signals, rate
limits, maintenance cost), with listing identity and availability signals investigated separately
(#26). A retrieval spike (#11, closed) demonstrated a working, permitted path on OLX.

The findings for OLX.ua are specific and load-bearing:

- `robots.txt` **allows** public listing-detail and category pages, and **disallows** search paths
  (`*/search/`, `?q=` query strings). The sitemap is a browse index only, not a search surface.
- Listing-detail pages embed structured `schema.org` JSON-LD, giving stable identity, price and
  currency, and an availability signal without scraping fragile markup.
- The OLX Terms of Service (effective 2024-12-20) prohibit automated aggregation of listings. There
  is no buyer-side read API: the OLX Partner API is seller-side only and cannot serve buyer reads.

So the only technically viable, robots-permitted path to the data Grail needs runs through public
listing-detail pages — and that path is at odds with the ToS aggregation clause. This decision
records which source to build first **and** makes the owner's acceptance of that ToS risk explicit.

## Decision drivers

- Availability of a permitted, robots-respecting access path that yields the required facts
  (identity, price, availability at an observation time), per ADR-0005.
- Best fit among sources actually available now for Grail's second-hand / deal-finding value, not
  new-retail catalogs.
- A demonstrated working path (spike #11) rather than an assumed one.
- Honest, recorded treatment of legal/ToS risk: name it, decide on it, and set a trigger to revisit
  — rather than leaving it implicit.
- Keeping the source set changeable: ADR-0005 already routes a loss of access to a product-shape
  reconsideration, not a mechanism change.

## Considered alternatives

### A. OLX via permitted public listing-detail pages + schema.org JSON-LD (chosen)

Retrieve only from `robots.txt`-permitted public listing-detail and category pages and read the
embedded `schema.org` JSON-LD. Do **not** touch robots-disallowed search paths (`*/search/`,
`?q=`), and do **not** rely on the seller-only Partner API. Best-fit available source for the
product, with a working prototype. Accepts the ToS aggregation risk (see below).

### B. Shafa as the initial source (#23)

No public API; `robots.txt` blocks both search and detail pages. Strictly worse than OLX on
permitted access — there is no robots-permitted path to the detail data at all. Rejected as the
initial integration.

### C. eBay Browse API + Ukrainian retail YML/XML feeds (#24)

Cleanly permitted (official API; published feeds) and attractive on legal footing, but skewed to
**new retail** rather than the second-hand/deal inventory Grail targets. A useful complement later,
not the initial integration. Deferred.

### D. Other C2C marketplaces — Vinted, Grailed, Kleinanzeigen, Facebook Marketplace (#24)

Each prohibits automated access in its Terms, with no permitted buyer-read path. Rejected; they do
not improve on OLX's position and add the same or worse legal exposure.

## Decision

**OLX is Grail's initial marketplace integration.** The OLX adapter retrieves **only** from
`robots.txt`-permitted public listing-detail and category pages and parses the embedded
`schema.org` JSON-LD for stable identity, price/currency, and availability at a known observation
time. It does **not** use robots-disallowed search paths (`*/search/`, `?q=`) and does **not** use
the seller-only Partner API.

The OLX Terms of Service (eff. 2024-12-20) prohibit automated aggregation. **This ToS risk is
explicitly accepted** by the owner as the cost of proceeding with the best available source, rather
than being eliminated or engineered away.

## Rationale

OLX is the only investigated source that is simultaneously a good product fit (second-hand/deal
inventory in the target market) and reachable through a `robots.txt`-permitted, maintainable path
that yields the ADR-0005 facts — and that path is proven, not assumed (#11). The permitted-access
envelope is drawn deliberately narrow (detail/category pages + JSON-LD, respecting robots) so the
residual legal concern is the ToS aggregation clause alone, not also a robots violation. Given no
buyer-side API exists, the realistic choice is "accept the ToS risk on the best-fit source" or "have
no viable source"; for an initial integration whose purpose is to validate the product, accepting a
bounded, named risk with a clear reconsideration trigger is the better call. Recording the risk as
**accepted — not eliminated** keeps the decision honest and revisitable.

## Positive consequences

- A concrete, proven first source unblocks the M4 marketplace pipeline on real data.
- The narrow permitted-access envelope (robots-respecting detail pages + JSON-LD) minimizes both the
  technical surface and the legal surface to a single, named ToS concern.
- schema.org JSON-LD gives stable identity, price, and availability with lower markup-fragility than
  ad-hoc scraping, improving maintainability.
- The legal risk is on the record and owned, with a defined trigger — not an undocumented assumption.

## Negative consequences

- The OLX ToS aggregation prohibition is **accepted, not resolved**: OLX could issue a takedown or
  actively block access at any time. Mitigated by staying strictly within the robots-permitted
  envelope, keeping the source set changeable (ADR-0005), and the reconsideration trigger below.
- Single-source dependence at the start: an OLX block has outsized impact until complementary
  sources (e.g. alternative C under #24) are added.
- Public-page retrieval remains exposed to anti-bot measures and markup/JSON-LD changes — the
  Critical risk inherited from ADR-0005.

## Validation

The access path is already demonstrated by the OLX retrieval spike (#11): real listings retrieved
through a permitted method, with stable identifiers, price, and an availability signal. Going
forward, adapter behavior is covered by fixture-based contract tests, and the adapter is constrained
to the permitted envelope (no search paths, no Partner API) as an explicit capability declaration.

## Reconsideration criteria

Revisit this decision if **OLX actively blocks access or issues a takedown** — i.e. the accepted ToS
risk materializes. On that trigger, revisit the **source mix** under ADR-0005 (bring forward the
deferred eBay Browse API + retail feeds, and reassess others), consistent with ADR-0005's direction
that a loss of permitted access reconsiders the product shape and sources, not the retrieval
mechanism. This ADR would then be superseded by a new one recording the revised initial source.

## References

- [ADR-0005](0005-marketplace-data-acquisition.md) — deterministic adapters retrieve; source set is
  changeable; loss of access reconsiders product shape
- [docs/ROADMAP.md](../ROADMAP.md) — M1 Feasibility (M1-12 "ADR: Select initial marketplace
  integration"), §30 "No viable marketplace data access" (Critical)
- #22 — Research permitted OLX data access methods
- #23 — Research permitted Shafa data access methods (rejected alternative)
- #24 — Research alternative marketplace and retailer sources (deferred/rejected alternatives)
- #26 — Investigate listing identity and availability signals
