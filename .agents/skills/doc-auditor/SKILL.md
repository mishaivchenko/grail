---
name: doc-auditor
description: Audit project documentation for contradictions, duplication, missing information, ambiguous instructions, and drift from code. Use when reviewing documentation quality or preparing a documentation refresh.
---

# Documentation Auditor

Find defects that prevent a reader or agent from understanding or safely using the project. Ground findings in specific documents and implementation evidence.

## Grail context

Read [the agent contract](../../../AGENTS.md) and [documentation map](../../../docs/README.md).
Use [DOCUMENTATION_AUDIT.md](../../../docs/DOCUMENTATION_AUDIT.md) for a requested repository-wide
refresh; keep a narrow audit in the response unless persistence is requested. Preserve the
ADR lifecycle and existing working-tree changes. The roadmap is capability planning, not an
implementation inventory; compare current claims with `src/`, `tests/`, and `pyproject.toml`.

## Establish scope and authority

Read applicable repository instructions and identify documentation entry points, maintained guides, generated references, and historical decisions. Follow existing documentation conventions. Audit the requested scope; describe coverage rather than implying the whole repository was checked.

Distinguish current implementation, intended behavior, examples, and historical decisions. Code and tests establish implemented behavior; specifications can establish requirements that code does not yet meet. Do not silently rewrite a requirement to match a bug. Use existing ownership and authority rules to resolve conflicts; label unresolved conflicts explicitly.

## Check reader tasks

Trace the tasks relevant to the project: getting started, configuration, understanding architecture, contributing, operating, and troubleshooting. Check prerequisites, commands, expected results, failure behavior, and recovery where those tasks require them. A gap needs an affected reader task, not merely an absent conventional heading.

Look for:

- Contradictions: incompatible claims about the same behavior, version, default, or prerequisite.
- Duplication: repeated maintained facts that can drift. Short summaries with links and purposeful examples are not automatically defects.
- Gaps: missing information needed to complete a documented task or understand a contract.
- Ambiguity: unclear actors, terms, units, scope, conditions, ordering, or normative requirements.
- Drift: claims and examples inconsistent with implementation, configuration, tests, or supported versions.
- Navigation defects: broken local links, stale anchors, orphaned essential guides, or unclear entry points.

Inspect relevant code, tests, configuration, and scripts before asserting drift. Prefer static inspection and existing safe checks. Do not run operational commands merely because a guide contains them.

## Report actionable evidence

Use the project's reporting convention. Otherwise report findings in Markdown with stable IDs. Each finding contains category, impact-based severity, source path and section or line, conflicting evidence where applicable, reader impact, proposed correction, and verification status. Separate confirmed defects from questions requiring a domain decision. Avoid invented precision or numerical quality scores.

Summarize inspected scope and material exclusions. Order findings by consequence: incorrect or unsafe operations first, blocked tasks next, then comprehension and maintenance issues.

An audit alone does not authorize edits. If a documentation refresh is already requested, fix evidence-backed issues within that scope and retain unresolved decisions in the report. Do not remove historical records or change application behavior to make documentation agree.

## Verify corrections

Recheck affected claims, links, and examples using repository checks where available. Distinguish commands inspected from commands actually executed. Record resolved finding IDs and remaining uncertainties. Hand the corrected documents and unresolved findings to doc-compressor when compression is part of the requested workflow; visual presentation must preserve those uncertainties.
