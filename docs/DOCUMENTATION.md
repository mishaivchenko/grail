# Maintain documentation as a product

[Documentation map](README.md) · [Audit](DOCUMENTATION_AUDIT.md)

Keep one maintained source for each fact. Markdown carries the complete contract for people
and agents; the HTML overview explains selected relationships and links back to those sources.
Preserve the repository's English documentation and stable section numbers unless a task
explicitly calls for a migration.

## Use the project skills

The repository contains three self-contained skills under `.agents/skills/`:

| Skill | Input | Result |
| --- | --- | --- |
| [doc-auditor](../.agents/skills/doc-auditor/SKILL.md) | Documents, relevant code/tests, ADRs | Evidence-backed findings with stable IDs and unresolved questions |
| [doc-compressor](../.agents/skills/doc-compressor/SKILL.md) | Corrected documents and audit findings | Clearer, denser Markdown preserving requirements and operational detail |
| [visual-explainer](../.agents/skills/visual-explainer/SKILL.md) | Canonical Markdown and verified implementation facts | Interactive HTML with source links and explicit implementation status |

Example requests from this repository:

```text
$doc-auditor Audit README.md and docs/ against the current implementation.
$doc-compressor Simplify the audited documents without losing constraints or examples.
$visual-explainer Update docs/diagrams/grail-overview.src.html from the canonical docs.
```

If a client does not discover local skills, explicitly give it the linked `SKILL.md` path.
The visual skill is vendored from nicobailon/visual-explainer, version 0.16.0, with a Grail
scope section and its MIT license. Its optional MCP, video, and presentation utilities are
not part of the Grail application dependency set.

## Audit, edit, then explain

1. Read the task, [AGENTS.md](../AGENTS.md), and the relevant canonical sources. Check the
   working tree so existing changes survive.
2. Identify contradictions, duplicated maintained facts, missing task prerequisites, ambiguous
   requirements, and code drift. Cite evidence; distinguish a stale description from a bug
   or unresolved design decision. Record important findings in [the audit](DOCUMENTATION_AUDIT.md).
3. Correct facts established by evidence. Keep architectural decisions needing owner review
   unresolved; proposed ADRs do not change active permissions.
4. Compress wording and link duplicated references. Preserve constraints, negations, command
   semantics, examples needed for execution, `INV-*` and `M*-*` IDs, and temporal qualifiers.
5. Refresh the visual source from the corrected documents. Mark current, planned, and proposed
   behavior. Keep evidence and uncertainty visible.
6. Run checks and inspect the visual output. Report inspected scope, actual validation, and
   remaining uncertainties. Do not infer remote CI or GitHub milestone status from local files.

## Rebuild the overview

From the repository root, with Node.js available:

```bash
node .agents/skills/visual-explainer/kit/render.mjs docs/diagrams/grail-overview.src.html
```

The renderer writes `grail-overview.html`, embedding the shared kit. Edit the `.src.html`, not
the generated output. Re-render and commit both together. Content selection is an editorial
step: rendering does not automatically synchronize Markdown claims into HTML.

When Chrome and `playwright-core` are available to the renderer, it also checks phone and
desktop layouts and writes a contact sheet. Inspect that sheet and fix reported errors.
Without them, rendering alone does not establish browser validation. Screenshot/check outputs
are local review artifacts; the source and final HTML are the maintained files.

The page needs no server or account. External font availability can change typography;
source links work relative to the checked-out repository. No essential fact depends on
hover, animation, color, or JavaScript alone.

## Verify the actual scope

```bash
bash scripts/check-docs.sh
uv run bash scripts/agent-verify.sh
git diff --check
```

The shell documentation check covers ADR entries and Markdown file targets, not heading
anchors, all asset links, rendered diagrams, or factual accuracy. Review changed links and
anchors, Markdown table rendering, code fences, and the visual page separately. Skill changes
also need frontmatter/reference validation and a realistic use check; a successful parser
does not prove a good audit or lossless compression.

Prefer targeted checks for documentation-only work. Do not execute destructive examples or
contact marketplaces simply to validate prose.
