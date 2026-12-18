# UI Prototype — Interaction Direction

> **Status: Raw / exploratory.** This is a throwaway, interactive HTML mockup used to
> explore *how* a single owner would live with Grail day to day. It contains fabricated
> demo data, no backend, and no committed design decisions. It exists as a tangible
> reference for the eventual UI direction — not as a specification. Nothing here is
> implemented or locked.

Prototype file: [`prototypes/grail-workspace.html`](prototypes/grail-workspace.html)
(open it directly in a browser).

This work begins to explore open product question #16 in
[PRODUCT_VISION.md](PRODUCT_VISION.md) — *"Which interaction interface provides the best
initial user experience?"* — but does not yet answer it definitively.

## Why this exists

Grail's North Star is **"Find better things, not more things,"** and its defining
constraint is **attention efficiency**: rare, meaningful opportunities instead of a feed.
That shapes *where* the product should live more than any individual screen does. The
prototype is the result of trying to find the most convenient place to use the service.

## Interaction model: two surfaces, one core

The central idea is that Grail inhabits two surfaces with different jobs, bridged by a
single queue of opportunities.

- **Telegram bot — the "hands and ears" (frequent, short, on the go).**
  - Push delivery of each opportunity: photo, price, two distinct scores (product
    **quality** and **deal** quality), a one-line reason, and availability freshness.
  - One-tap triage: *interested / skip / save / bought* (plus feedback for learning).
  - The queue accumulates on its own — unread opportunities simply wait.
  - Quick intention capture in natural language
    (e.g. *"a light down jacket to replace my Rab Zero G, size L, up to 6000 UAH, used is fine"*),
    parsed into an intention draft for confirmation.

- **Web console — the "deep work" surface (rare, deliberate, large screen).**
  - Full opportunity dossier: the two scores, evidence behind the quality assessment,
    fair-value reasoning with comparable offers, availability + direct listing link, and an
    explicit *confidence / what is still unknown* block.
  - Intention management (budget, constraints, priority, frequency, pause/complete).
  - History and monitoring settings.

- **The bridge.** New findings arrive as an ambient stack in the corner (standing in for
  Telegram push); expanding it reveals the triage chat; "open in console" deep-links
  straight to that finding's dossier. Ambient triage at the edge, depth in the center.

## Notable idea surfaced during exploration

The prototype includes an early **"map of alternatives"** view — a spatial layout that
explores comparable product *models* around an intention, not individual listings
(*"explore models, not listings; a deal's availability does not determine a product's
value"*). This directly serves two differentiators from the vision — **Alternative
Discovery (§7.4)** and **Product Intelligence (§7.7)** — and is worth carrying forward as a
dedicated discovery mode, independent of the shell it ends up in.

## How it was produced

Three deliberately different directions were explored to cover the design space:

1. **Editorial** — warm, quiet-luxury, calm typography.
2. **Console / instrument** — dark, precise, "private intelligence terminal."
3. **Constellation** — a spatial map of pursuits.

`grail-workspace.html` is the console-based synthesis, with the alternatives map folded in.

## Explicitly not decided

- Final visual direction, palette, and typography.
- Whether the deep surface stays a plain web app or is later wrapped (desktop/native).
- The real shape of the alternatives/discovery map.
- Any technical approach — this prototype is disposable and should not seed implementation.
