# OLX adapter (seed)

Deterministic retrieval of OLX (Ukraine) listing facts — the production seed from
[spike 0001](../../../../docs/spikes/0001-olx-retrieval-feasibility.md). Per ADR-0005,
this adapter retrieves; language models never do.

## Access posture (read before extending)

- **Permitted paths only.** `OlxClient` fetches `robots.txt`-permitted pages: category
  browse pages and listing detail pages (`/d/uk/obyavlenie/…-ID<code>.html`). It refuses
  `*/search/` and `q=` keyword-search URLs, which `robots.txt` disallows.
- **Risk accepted explicitly.** OLX's Terms of Service restrict automated aggregation.
  This adapter runs on the robots-permitted public-access path with that risk accepted
  (decision recorded in spike 0001). Keep volume bounded; `min_interval_seconds` throttles
  requests single-flight.
- **Untrusted input.** HTML is parsed as data (schema.org JSON-LD → typed observation),
  never executed.

## Shape

| Module | Role |
|---|---|
| `models.py` | `ListingObservation`, `Availability`, `Condition` (immutable, typed). |
| `parser.py` | `parse_listing(html, *, observed_at)` — pure; reads JSON-LD `Product`/`Offer`. |
| `client.py` | `OlxClient` — bounded, robots-aware HTTP; `get_observation(url)`. |

## Facts retrieved (from JSON-LD)

Stable `external_id` (`sku`), canonical URL, title, description, price + currency,
condition, availability signal, location, images.

Availability: active → `IN_STOCK`; removed (`HTTP 404`) → `REMOVED`. A live
active→sold transition is not yet confirmed (see spike 0001 gaps).

## Tests

Fixture-based contract tests in `tests/adapters/olx/` (no network). Run:

```sh
PYTHONPATH=src uv run --with pytest --with httpx python -m pytest tests/adapters/olx -q
```

Once M0 (#3) declares `httpx`/`pytest` as project deps, drop the `--with` flags.
