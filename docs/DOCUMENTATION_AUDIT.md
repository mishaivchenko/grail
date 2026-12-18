# Documentation audit — 2026-12-18

[Documentation map](README.md) · [Maintenance workflow](DOCUMENTATION.md)

**Outcome:** the entry documents distinguish the implemented application foundation and
integration seeds from the target product. The long specifications have navigable Markdown structure. Configuration and ADR
references have one maintained home; the visual overview points back to those sources.

## Scope and evidence

Reviewed current runtime claims against `src/grail/config/settings.py`, the HTTP app and
health handler, both health smoke tests, `pyproject.toml`, `.python-version`, `.env.example`,
CI, and the verification scripts. Reviewed onboarding, contribution guidance, the four core
specifications' structure, near-term execution scope, and ADR cross-references.

This is not an exhaustive domain-design review of every future requirement. GitHub issue
completion, remote CI runs, marketplace feasibility, deployment readiness, and probabilistic
model quality were not checked. The UI prototype remains exploratory.

The initial audit used the isolated documentation branch from `b7ef06a`. Its validation
record below describes that snapshot. The PR review after merge commit `0692238`
also checked the newly present OLX adapter, model gateway, and vendored MCP startup.

## Resolved findings

### DOC-001 — High · implementation drift

**Evidence:** the original README said the app was not initialized and no stack components
were installed, alongside run instructions. The HTTP application, settings, dependencies,
tests, and CI workflow already exist.

**Impact:** a new contributor cannot tell whether to bootstrap or run the project.
**Correction:** [README](../README.md) states the implemented subset and separates installed,
accepted-but-unimplemented, and planned technology. Local code is not treated as milestone acceptance.

### DOC-002 — Medium · missing document structure

**Evidence:** product vision, domain model, architecture, and roadmap used plain numbered
lines as headings and tab-separated rows as tables. Product vision also started with a
terminal paste-control sequence; architecture trees and roadmap templates were unfenced text.

**Impact:** rendered pages lose hierarchy; agents cannot reliably target sections or cells.
**Correction:** real headings, GFM tables, fenced trees/templates, navigation links, and
scope notes. Formatting conversion was checked for identical content-token order before
the separately described factual edits. Section numbers and invariant/planning IDs are retained.

### DOC-003 — Medium · ambiguous configuration behavior

**Evidence:** README implied a SQLAlchemy URL contract and active log-level control.
[`Settings`](../src/grail/config/settings.py) declares an optional string URL; the app only
uses `app_name`. No logging configuration or database connection is implemented.

**Impact:** users expect behavior that setting a variable does not provide.
**Correction:** [the configuration reference](DEVELOPMENT.md#configuration) separates value
validation from actual effects, documents precedence/caching, and marks placeholders.
Settings docstrings and the environment example now match those limits; runtime behavior
was not changed.

### DOC-004 — Medium · stale execution instructions

**Evidence:** roadmap §33 instructed deferring the FastAPI app, settings, CI, and workflow
docs, all of which now exist.

**Impact:** subsequent work could duplicate or remove the foundation.
**Correction:** a dated implementation note retains the thin-foundation intent and proceeds
to the retrieval feasibility gate. Historical iteration material is explicitly subordinate.

### DOC-005 — Medium · conflicting ADR registries

**Evidence:** architecture §28 assigned ADR-0006 to future durable execution, although the
canonical ADR index does not contain that decision. A concurrent draft used that identifier
for a development factory.

**Impact:** duplicate registries can assign the same identifier to different decisions.
**Correction:** architecture links to the [canonical index](adr/README.md#index). Future
decision topics remain listed without competing reserved identifiers; existing ADRs are preserved.

### DOC-006 — Medium · duplicate, incompatible templates

**Evidence:** roadmap §23 carried a second ADR template using a `## Status` block; the canonical
ADR process and checker use a `- **Status:**` metadata line.

**Impact:** following the roadmap template can fail the repository's own check.
**Correction:** link the canonical [ADR template](adr/README.md#template), retaining its
required content and review lifecycle. Issue/spike examples are fenced, not document headings.

### DOC-007 — Medium · ambiguous delivery scope

**Evidence:** the broad milestone graph includes AI before M9; §33 scopes a smaller no-AI
monitor and explicitly takes precedence for near-term execution. Architecture describes leases
and separate roles without that short-path context. Package version `0.1.0` resembles a planned
MVP release label.

**Impact:** target architecture can be mistaken for first-release scope or shipped capability.
**Correction:** entry points link to §33; architecture marks the reduced single-loop path;
roadmap distinguishes provisional release labels, first monitor, and broader MVP. No milestone
requirements or architecture decisions were removed.

### DOC-008 — Low · duplicated onboarding and weak entry points

**Evidence:** README, contributing, and development repeated command lists, tool explanations,
and status claims. The documentation set lacked a central reading path.

**Impact:** readers scan repeated prose and maintained facts drift.
**Correction:** [the map](README.md) routes by task; development owns commands/settings,
contributing owns process, and README owns orientation. The long specifications retain detail.

### DOC-009 — Medium · overstated validation guarantees

**Evidence:** development claimed a local aggregate pass meant CI would pass. The aggregate
skips absent tools; `check-docs.sh` checks Markdown file paths but not anchors or HTML.

**Impact:** a green result can be mistaken for broader verification than was performed.
**Correction:** frozen setup matches CI installation; [quality checks](DEVELOPMENT.md#quality-checks)
describe conditional coverage and separate local results from remote evidence.

### DOC-010 — Low · unclear secret guidance

**Evidence:** onboarding prohibited real secrets in the ignored `.env` while future operational
configuration requires credentials. The example correctly prohibits committing secrets.

**Impact:** readers cannot distinguish local configuration from publishable examples.
**Correction:** explicitly keep credentials out of commits, examples, and generated docs;
retain environment variables/mounted files as supported operational guidance.

### DOC-012 — High · implementation drift after branch synchronization

**Evidence:** the synchronized branch contains the OLX adapter, model gateway, contract tests,
and ADR-0007/0009. The entry documents and overview still described both integrations as planned.

**Correction:** update the README, documentation map, architecture, near-term roadmap,
and rendered overview to reflect the implemented components and remaining workflow gaps.

### DOC-013 — Medium · missing model settings

**Evidence:** `Settings` and `.env.example` declare three model settings that DEVELOPMENT omitted.

**Correction:** document their defaults, types, effects, and the optional live smoke script
in [the configuration reference](DEVELOPMENT.md#configuration).

### DOC-014 — Medium · missing MCP package metadata

**Evidence:** the vendored MCP server read a package manifest from the upstream checkout layout.
That manifest and its Node dependencies were absent from the Grail skill.

**Correction:** provide a skill-local manifest for the optional MCP dependencies, resolve the
version relative to the server, and document installation from the Grail checkout.

## Open findings and decisions

### DOC-011 — Medium · dependency-arrow convention needs owner clarification

[ADR-0002](adr/0002-modular-monolith.md#rationale) and AGENTS describe direction as
`domain → application → infrastructure/workflows/transport → composition root`, while
[architecture §10.2](ARCHITECTURE.md#102-dependency-direction) draws import dependencies
from the composition root toward the domain. Their accompanying prose protects domain
independence, but the arrow notation does not say whether it means imports or layer ordering.

**Recommendation:** name the relation explicitly and align the notation in a reviewed
documentation clarification. No dependency policy or accepted ADR was silently rewritten here.
This question blocks interpreting that arrow as a new import rule, not the documentation refresh.

### Product policies remain deliberately open

The OLX spike and ADR-0009 establish initial detail retrieval, identity, and availability
signals. Roadmap §33 still requires evidence-backed choices for discovery, broader identity
normalization, availability verification, notification thresholds/suppression, frequency,
private-chat binding, and evidence retention. The visual overview exposes these gaps; it does not invent defaults.

## Initial validation record

- Project skill frontmatter validation: passed for all three skills. The vendored visual
  skill's compatibility note was moved into its body to match the local validator schema.
- Formatting conversion: content-token sequence preserved before factual corrections;
  all 24 invariant statements and 230 roadmap planning-ID occurrences retained in order.
- Local Markdown/HTML inline targets and Markdown heading anchors: 207 checked across
  18 Markdown documents and the HTML source with a temporary standard-library checker. External URLs and arbitrary Markdown extensions were not validated.
- Measured compression: README 1,049 → 513 words, CONTRIBUTING 899 → 495,
  DEVELOPMENT 681 → 564. Full specifications retain their detailed requirements.
- Repository aggregate: documentation consistency, Ruff format/lint, Pyright, and both health
  tests passed locally. Remote CI was not queried.
- Visual render: succeeded with four captioned figures and three flows; the kit is embedded.
  Browser validation remains incomplete: Chrome did not start through the renderer, and the
  connected browser host was unavailable. Layout, stepper behavior, and search still require
  a browser review; no screenshot or interaction pass is claimed.

## PR review validation after synchronization

- Documentation consistency, Ruff formatting and lint, Pyright, and all 36 pytest tests
  passed with the locked environment. Added local link targets resolve.
- The MCP server installed its optional dependencies and completed a real stdio handshake,
  tool/prompt/resource discovery, preparation, and rendering to a temporary directory.
  npm audit reported zero vulnerabilities for the MCP dependencies.
- The overview was re-rendered and checked at 390px and 1280px, including dark mode and
  the stepped flow. Shortened figure labels and adjusted heading spacing to resolve visual
  checker findings. The final renderer reported no visual problems.
- Live OLX and inference requests were outside the review validation scope.
