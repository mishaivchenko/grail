---
name: doc-compressor
description: Increase project documentation information density while preserving meaning, operational detail, and readability for humans and agents. Use when simplifying verbose documentation, consolidating repeated explanations, or editing documentation after an audit.
---

# Documentation Compressor

Reduce the effort required to find and understand information. Shorter text is useful only when it preserves the document's factual and operational contract.

## Grail context

Follow [the documentation workflow](../../../docs/DOCUMENTATION.md). Keep the English source
documents, numbered sections, `INV-*` invariants, and `M*-*` planning IDs stable. Preserve the
distinction between the first deterministic monitor and the broader operational MVP. Use
[the documentation map](../../../docs/README.md) to consolidate maintained facts in their owner.

## Preserve the contract

Read repository instructions, the target documents, relevant audit findings, and directly related references. Identify the document's audience and purpose before editing. Preserve the established language and distinguish requirements, recommendations, examples, and observed behavior.

Before rewriting, identify the facts that must survive: actors, actions, conditions, exceptions, defaults, units, constraints, prerequisites, ordering, failure modes, recovery, and decision rationale. Preserve negation and requirement strength. Keep meaningful examples, configuration keys, API names, exact command semantics, and machine-readable schemas intact.

Do not resolve contradictions by deleting one side without evidence. Carry unresolved audit findings forward or label uncertainty where it affects use.

## Compress for retrieval and use

- Put the answer or action first; remove filler, repeated introductions, and restatements.
- Use one term per concept and define unfamiliar abbreviations once in the relevant reading context.
- Consolidate repeated maintained facts into a clear canonical location, with contextual summaries and links where readers need them.
- Prefer precise verbs and explicit conditions to dense noun phrases or unexplained shorthand.
- Use numbered steps when order matters, lists for parallel items, and tables for compact comparisons. Avoid tables containing long narrative paragraphs.
- Split reference material from procedural explanation when this improves navigation; do not fragment short coherent guides merely to reduce file length.
- Preserve stable paths and headings when practical. If moving content or changing an anchor, update affected inbound links.

Keep canonical Markdown understandable without JavaScript or a visual page. Use descriptive headings, fenced code with language labels, explicit link targets, and text explanations of essential diagrams. Do not introduce a parallel machine-only copy that must be maintained manually.

## Check semantic equivalence

Review the before/after diff against the preserved facts, not merely word count. Every removed substantive statement must be redundant, explicitly relocated, or corrected using cited evidence. If a shorter version loses a prerequisite, caveat, example needed for execution, or rationale needed for a decision, restore it.

Run applicable documentation checks and inspect commands and configuration examples for accidental changes. Report any intentional factual corrections separately from wording edits. Report before/after size only when measured over comparable scope; reduction is not evidence of semantic equivalence.

If visual-explainer is part of the requested workflow, use the resulting Markdown as its source, link the visual output back to canonical sections, and preserve uncertainty and limitations. Essential facts must remain available in the text documents.
