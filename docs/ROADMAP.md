# Grail — Engineering Roadmap

[Documentation map](README.md) · [Visual overview](diagrams/grail-overview.html)

> Capability plan. [§33](#33-initial-execution-plan) controls the near-term sequence; GitHub issues track acceptance.

**Jump to:** [Roadmap Overview](#3-roadmap-overview) · [Milestone Dependencies](#4-milestone-dependencies) · [M0 — Engineering Foundation](#5-m0--engineering-foundation) · [Release Strategy](#19-release-strategy) · [Risk Management](#30-risk-management) · [Initial Execution Plan](#33-initial-execution-plan) · [v1 build — search intents and persistence (M2); normalization, stable listing identity,](#3-v1-build--search-intents-and-persistence-m2-normalization-stable-listing-identity) · [After v1 — introduce intelligence deliberately (M6–M8): product identification, deal](#4-after-v1--introduce-intelligence-deliberately-m6m8-product-identification-deal)

| Metadata | Value |
| --- | --- |
| Version | 0.1.0 |
| Status | Draft |
| Last updated | 2026-12-18 |
| Related documents | PRODUCT_VISION.md, DOMAIN_MODEL.md, ARCHITECTURE.md |
| Development strategy | Incremental vertical delivery |
| Project management | GitHub Issues and Milestones |

## 1. Purpose

This document defines the development roadmap for Grail.

It translates the product vision, domain model, and architectural direction into independently verifiable engineering milestones.

The roadmap prioritizes:

* Early validation of critical assumptions.
* Incremental delivery of useful functionality.
* Architectural consistency.
* Reliable execution.
* Measurable intelligence quality.
* Sustainable development practices.
* Continuous learning and improvement.

The roadmap is not a fixed delivery schedule.

Milestones may be revised based on implementation experience, technical research, operational constraints, and user feedback.

## 2. Development Philosophy

### 2.1. Vertical Delivery

Development should prioritize complete functional slices rather than isolated technical layers.

A functional slice may include:

* Domain behavior.
* Application operations.
* Persistence.
* External integration.
* Execution.
* API exposure.
* Tests.
* Operational visibility.

Each slice should introduce only the infrastructure required to support its intended behavior.

### 2.2. Working Software First

Every completed milestone must leave the repository in a working state.

Partially implemented architectural components should not accumulate without a demonstrated use case.

### 2.3. Research Before Commitment

High-risk technical assumptions should be investigated through focused research spikes.

Examples include:

* Marketplace accessibility.
* Local model capabilities.
* Durable execution requirements.
* Agent framework suitability.
* Product identification accuracy.
* Market valuation feasibility.

Research outcomes should inform ADRs and implementation issues.

### 2.4. Progressive Intelligence

AI capabilities should evolve from bounded model-assisted operations toward explicit multi-agent workflows and controlled autonomous discovery.

The system should establish deterministic correctness before delegating decisions to intelligence components.

### 2.5. Continuous Evaluation

Agent behavior must be evaluated against representative datasets.

Changes to models, prompts, tools, and orchestration strategies should be measurable.

### 2.6. Sustainable Complexity

New infrastructure must solve an existing or clearly demonstrated problem.

Architectural flexibility does not justify implementing every anticipated future capability.

## 3. Roadmap Overview

| Milestone | Name | Primary Outcome |
| --- | --- | --- |
| M0 | Engineering Foundation | Working repository and development environment |
| M1 | Feasibility and Technical Research | Validated external integration and model assumptions |
| M2 | Search Management | Persistent purchasing intentions |
| M3 | Deterministic Search Pipeline | Complete fixture-based search workflow |
| M4 | Marketplace Integration | Real listings from a validated external source |
| M5 | Reliable Background Execution | Scheduled and recoverable marketplace monitoring |
| M6 | Intelligence Foundation | Validated model integration and first production agents |
| M7 | Agent Orchestration | Observable multi-step intelligent workflows |
| M8 | Product and Deal Intelligence | Evidence-supported purchasing recommendations |
| M9 | MVP Operational Release | Useful continuous personal monitoring |
| M10 | Autonomous Discovery | Proactive exploration of relevant products |
| M11 | Personalization and Inventory | Feedback-driven and ownership-aware recommendations |
| M12 | External Interfaces | Convenient user and agent interaction |
| M13 | Operational Maturity | Improved reliability, efficiency, and maintainability |

Milestones represent capability boundaries rather than mandatory release dates.

Independent research and implementation issues may be executed in parallel where appropriate.

## 4. Milestone Dependencies

```mermaid
flowchart TD
    M0[M0 Engineering Foundation]
    M1[M1 Technical Research]
    M2[M2 Search Management]
    M3[M3 Deterministic Pipeline]
    M4[M4 Marketplace Integration]
    M5[M5 Background Execution]
    M6[M6 Intelligence Foundation]
    M7[M7 Agent Orchestration]
    M8[M8 Deal Intelligence]
    M9[M9 MVP Release]
    M10[M10 Autonomous Discovery]
    M11[M11 Personalization]
    M12[M12 External Interfaces]
    M13[M13 Operational Maturity]
    M0 --> M1
    M0 --> M2
    M2 --> M3
    M1 --> M4
    M3 --> M4
    M4 --> M5
    M1 --> M6
    M3 --> M6
    M5 --> M7
    M6 --> M7
    M7 --> M8
    M8 --> M9
    M9 --> M10
    M9 --> M11
    M9 --> M12
    M10 --> M13
    M11 --> M13
    M12 --> M13
```

The dependency graph defines major capability prerequisites.

It does not prevent early experimentation with later capabilities.

## 5. M0 — Engineering Foundation

**Repository evidence (2026-12-18):** Python package, settings, FastAPI health endpoint, pytest smoke tests, quality configuration, CI workflow, templates, and development guide exist. GitHub issues track acceptance. The issue list is planning history.

### Goal

Establish a minimal, reproducible, maintainable engineering foundation.

### Scope

* GitHub repository.
* Core project documentation.
* Initial architectural decisions.
* Python development environment.
* Dependency management.
* Code quality tooling.
* Minimal FastAPI application.
* Continuous integration.
* Contributor and agent instructions.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M0-01 | Initialize GitHub repository |
| M0-02 | Establish core product and architecture documentation |
| M0-03 | Define ADR format and decision lifecycle |
| M0-04 | ADR: Select primary programming language |
| M0-05 | ADR: Adopt modular monolith architecture |
| M0-06 | Initialize Python project using uv |
| M0-07 | Configure Ruff formatting and linting |
| M0-08 | Configure Pyright static type checking |
| M0-09 | Bootstrap minimal FastAPI application |
| M0-10 | Implement application configuration |
| M0-11 | Establish pytest testing infrastructure |
| M0-12 | Configure GitHub Actions CI |
| M0-13 | Define AI-assisted development guidelines |
| M0-14 | Establish GitHub issue and pull request templates |
| M0-15 | Document local development workflow |

### Acceptance Criteria

* A developer can clone the repository and reproduce the development environment.
* Dependencies are declared and locked.
* The application starts successfully.
* A health endpoint returns a valid response.
* Formatting, linting, type checking, and tests can be executed locally.
* CI executes the same quality checks.
* Core documentation is available in the repository.
* Architectural decisions have explicit statuses.
* No unnecessary application modules or infrastructure are introduced.

### Out of Scope

* Marketplace integrations.
* Agent frameworks.
* Background workers.
* Production database schemas.
* User interfaces.
* Product recommendation logic.

### Deliverable

A minimal application with a reproducible development workflow and passing CI.

## 6. M1 — Feasibility and Technical Research

### Goal

Validate the assumptions that present the greatest technical and operational risks.

### Scope

* Marketplace access feasibility.
* Source capabilities and restrictions.
* Local inference runtime.
* Model capability evaluation.
* Agent framework evaluation.
* Persistence and execution strategy research.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M1-01 | Research permitted OLX data access methods |
| M1-02 | Research permitted Shafa data access methods |
| M1-03 | Research alternative marketplace and retailer sources |
| M1-04 | Define marketplace source capability matrix |
| M1-05 | Investigate listing identity and availability signals |
| M1-06 | Validate local Kimi inference endpoint |
| M1-07 | Evaluate local model structured output capabilities |
| M1-08 | Evaluate local model tool-calling capabilities |
| M1-09 | Compare PydanticAI with alternative agent approaches |
| M1-10 | Research durable background execution options |
| M1-11 | ADR: Select primary persistence strategy |
| M1-12 | ADR: Select initial marketplace integration |
| M1-13 | ADR: Define model integration boundary |
| M1-14 | Document technical risks and mitigation strategies |

### Marketplace Research Requirements

Each investigated source should be evaluated against:

* Permitted access methods.
* Available APIs, feeds, or notifications.
* Search capabilities.
* Listing identifiers.
* Listing detail availability.
* Price information.
* Availability signals.
* Pagination.
* Rate limits.
* Authentication requirements.
* Expected maintenance cost.
* Operational restrictions.

Research should not assume that public accessibility automatically permits automated collection.

### Model Research Requirements

The local inference runtime should be evaluated against:

* API compatibility.
* Supported models.
* Context limits.
* Structured output reliability.
* Tool calling.
* Response latency.
* Memory consumption.
* Concurrent execution.
* Error handling.
* Usage reporting.
* Multimodal capabilities, where available.

### Acceptance Criteria

* At least one viable initial data source is identified, or the lack of viable sources is documented as a blocking product risk.
* Source capabilities and limitations are documented.
* Representative source fixtures are available through permitted means.
* The local inference runtime has been tested.
* Initial model capability results are recorded.
* Agent framework selection is supported by practical experiments.
* Major unresolved risks are visible in GitHub Issues.

### Out of Scope

* Production-ready marketplace integrations.
* Full agent implementation.
* Complete orchestration infrastructure.
* Large-scale data collection.

### Deliverable

A technical feasibility report and evidence-supported architectural decisions.

## 7. M2 — Search Management

### Goal

Allow the buyer to persist and manage purchasing intentions independently of marketplace execution.

### Scope

* PostgreSQL integration.
* Database migrations.
* Buyer profile.
* Search intention lifecycle.
* Search constraints and preferences.
* Basic REST API.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M2-01 | Configure PostgreSQL development environment |
| M2-02 | Establish SQLAlchemy database integration |
| M2-03 | Establish Alembic migrations |
| M2-04 | Implement initial BuyerProfile domain model |
| M2-05 | Implement Money and purchasing constraint value objects |
| M2-06 | Implement SearchIntent domain model |
| M2-07 | Implement SearchIntent lifecycle transitions |
| M2-08 | Implement search intention persistence |
| M2-09 | Implement create and update search intention use cases |
| M2-10 | Implement activate, pause, complete, and cancel operations |
| M2-11 | Expose search intention REST endpoints |
| M2-12 | Implement buyer profile management endpoints |
| M2-13 | Establish PostgreSQL integration testing |
| M2-14 | Validate persistence and lifecycle invariants |

### Acceptance Criteria

The buyer can:

* Create a persistent profile.
* Define explicit preferences.
* Create a purchasing intention.
* Specify mandatory constraints.
* Assign a priority.
* Update the intention.
* Activate or pause the intention.
* Complete or cancel the intention.
* Retrieve stored intentions after an application restart.

Invalid lifecycle transitions are rejected.

Persistence and domain invariants are covered by automated tests.

### Out of Scope

* Automated search execution.
* Marketplace communication.
* Natural language interpretation.
* Product research.
* Recommendation ranking.

### Deliverable

A persistent and testable search registry accessible through the application API.

## 8. M3 — Deterministic Search Pipeline

### Goal

Establish the first complete search workflow using controlled marketplace fixtures.

### Scope

* Marketplace adapter contracts.
* Fixture-based source implementation.
* Search strategies and queries.
* Listing normalization.
* Listing identity.
* Observation history.
* Deduplication.
* Availability verification contracts.
* Basic deterministic recommendations.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M3-01 | Define marketplace source capability contracts |
| M3-02 | Define normalized listing observation contracts |
| M3-03 | Implement fixture-based marketplace adapter |
| M3-04 | Implement manually configured search strategies |
| M3-05 | Implement source-specific search query representation |
| M3-06 | Implement Listing identity and persistence |
| M3-07 | Implement immutable listing observations |
| M3-08 | Implement source-level listing deduplication |
| M3-09 | Implement search result associations |
| M3-10 | Implement SearchRun execution records |
| M3-11 | Implement deterministic constraint evaluation |
| M3-12 | Implement availability observation contracts |
| M3-13 | Implement basic recommendation eligibility |
| M3-14 | Implement manually triggered search workflow |
| M3-15 | Expose search execution and result endpoints |
| M3-16 | Establish fixture-based end-to-end tests |

### Reference Workflow

```mermaid
flowchart LR
    Intent[Search Intent]
    Strategy[Search Strategy]
    Adapter[Fixture Adapter]
    Listings[Listing Observations]
    Filter[Constraint Evaluation]
    Verify[Availability Check]
    Results[Recommendations]
    Intent --> Strategy
    Strategy --> Adapter
    Adapter --> Listings
    Listings --> Filter
    Filter --> Verify
    Verify --> Results
```

### Acceptance Criteria

A complete search can be executed against deterministic fixture data.

The workflow must demonstrate:

* Retrieval of matching listings.
* Normalization of source data.
* Stable listing identity.
* Duplicate detection.
* Historical observations.
* Mandatory constraint enforcement.
* Explicit unknown values.
* Availability evaluation.
* Recommendation creation.
* Search execution history.

Executing the same fixture search repeatedly must not create unintended duplicate listings or recommendations.

### Out of Scope

* Real marketplace integration.
* Scheduled execution.
* Advanced market valuation.
* AI-assisted search.
* Autonomous discovery.

### Deliverable

The first complete end-to-end Grail workflow, independent of external services.

## 9. M4 — Marketplace Integration

### Goal

Replace fixture-only marketplace execution with at least one validated real-world source.

### Scope

* Source adapter implementation.
* External request handling.
* Listing extraction.
* Source-specific normalization.
* Availability verification.
* Operational error classification.
* Adapter contract tests.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M4-01 | Implement selected marketplace adapter |
| M4-02 | Implement source-specific search request generation |
| M4-03 | Implement listing extraction and normalization |
| M4-04 | Implement source listing identity resolution |
| M4-05 | Implement pagination where supported |
| M4-06 | Implement direct listing retrieval |
| M4-07 | Implement source-specific availability verification |
| M4-08 | Implement timeout and rate-limit handling |
| M4-09 | Implement source error classification |
| M4-10 | Establish adapter contract test fixtures |
| M4-11 | Add source configuration and operational controls |
| M4-12 | Execute first real marketplace search |
| M4-13 | Document source limitations and maintenance requirements |

### Acceptance Criteria

* A real search intention can produce listings from an external source.
* Results contain direct listing references.
* Listing identities remain stable across repeated searches where source identifiers permit.
* Price and currency are normalized.
* Availability verification distinguishes unavailable, unknown, and failed verification outcomes.
* External failures do not corrupt existing observations.
* Source limitations are documented.
* Automated tests do not require unrestricted live marketplace access.

### Out of Scope

* Universal marketplace coverage.
* Circumvention of platform access restrictions.
* Advanced cross-market duplicate detection.
* Continuous background monitoring.
* AI-generated search strategies.

### Deliverable

A manually executable search pipeline producing real, persisted marketplace observations.

## 10. M5 — Reliable Background Execution

### Goal

Enable persistent, scheduled, recoverable search execution.

### Scope

* Durable job execution.
* Scheduling.
* Worker runtime.
* Retry policies.
* Execution history.
* Recovery after interruption.
* Monitoring and availability freshness.
* Basic notification deduplication.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M5-01 | ADR: Select durable background execution strategy |
| M5-02 | Implement durable job representation |
| M5-03 | Implement transactional job creation |
| M5-04 | Implement concurrent-safe job claiming |
| M5-05 | Implement worker runtime |
| M5-06 | Implement job leases and recovery |
| M5-07 | Implement retry policies and failure classification |
| M5-08 | Implement execution cancellation |
| M5-09 | Implement persistent monitoring schedules |
| M5-10 | Implement scheduler runtime |
| M5-11 | Prevent overlapping search executions |
| M5-12 | Implement missed-run coalescing |
| M5-13 | Implement availability freshness policies |
| M5-14 | Implement meaningful listing change detection |
| M5-15 | Implement recommendation suppression and deduplication |
| M5-16 | Expose execution history and failure information |
| M5-17 | Establish worker recovery and concurrency tests |
| M5-18 | Configure API, scheduler, and worker deployment roles |

### Acceptance Criteria

* Active search intentions can execute periodically.
* Paused intentions do not execute automatically.
* Jobs survive application restarts.
* Interrupted jobs can be recovered.
* Concurrent workers do not intentionally claim the same active lease.
* Repeated execution does not create unintended duplicate business effects.
* Temporary failures are retried within configured limits.
* Permanent failures are visible.
* Previously successful observations survive partial failures.
* Unchanged offers do not repeatedly generate recommendations.
* Stale availability is represented explicitly.

### Failure Scenarios

The milestone must demonstrate recovery from:

* Worker termination.
* Temporary database connectivity failure.
* Temporary marketplace unavailability.
* Duplicate execution requests.
* Expired worker leases.
* Scheduler downtime.

### Out of Scope

* General-purpose workflow engine implementation.
* Distributed message brokers.
* Complex agent coordination.
* Multi-tenant scheduling.

### Deliverable

A continuously operating deterministic marketplace monitoring system.

## 11. M6 — Intelligence Foundation

### Goal

Introduce reliable, bounded, measurable AI capabilities.

### Scope

* Model integration boundary.
* Local and remote model configuration.
* Structured model outputs.
* Agent contracts.
* Prompt versioning.
* Execution budgets.
* Agent records.
* Initial evaluation datasets.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M6-01 | ADR: Select initial agent framework |
| M6-02 | Implement model provider configuration |
| M6-03 | Implement local inference adapter |
| M6-04 | Implement one remote model adapter |
| M6-05 | Define typed agent input and output contracts |
| M6-06 | Implement structured output validation |
| M6-07 | Implement bounded model invocation retries |
| M6-08 | Implement model capability declarations |
| M6-09 | Implement explicit model routing policies |
| M6-10 | Implement agent execution budgets |
| M6-11 | Implement agent execution records |
| M6-12 | Establish prompt versioning conventions |
| M6-13 | Establish controlled model test doubles |
| M6-14 | Establish evaluation dataset format |
| M6-15 | Implement Intent Interpretation Agent |
| M6-16 | Implement Search Planner Agent |
| M6-17 | Evaluate intent interpretation quality |
| M6-18 | Evaluate search planning quality |

### Initial Agent: Intent Interpretation

Input:

* Natural language purchasing request.
* Relevant buyer preferences.
* Existing search intention, when applicable.

Output:

* Proposed objective.
* Intent type.
* Mandatory constraints.
* Flexible preferences.
* Budget information.
* Unresolved ambiguities.

The agent must not directly persist or activate a search intention.

### Initial Agent: Search Planner

Input:

* Validated search intention.
* Buyer context.
* Supported source capabilities.

Output:

* Candidate products.
* Search terms.
* Source selection.
* Proposed search queries.
* Unresolved research requirements.

The resulting strategy must pass application validation.

### Acceptance Criteria

* At least one validated model provider is integrated.
* Local inference is supported if feasibility research confirms sufficient capabilities.
* Agent outputs use validated structured contracts.
* Invalid model output cannot silently mutate domain state.
* Agent execution records identify model and prompt versions.
* Execution limits are enforced.
* Deterministic tests do not require live model providers.
* Representative evaluation datasets exist.
* Baseline evaluation results are documented.
* Natural language purchasing requests can produce proposed search intentions.
* Search intentions can produce proposed search strategies.

### Out of Scope

* Unrestricted autonomous agents.
* Recursive agent delegation.
* Automatic preference mutation.
* Complex multi-agent workflows.
* Model fine-tuning.

### Deliverable

A measurable intelligence foundation with the first useful agents.

## 12. M7 — Agent Orchestration

### Goal

Coordinate deterministic operations and specialized agents within explicit, observable workflows.

### Scope

* Workflow definitions.
* Persistent workflow execution state.
* Typed step contracts.
* Agent coordination.
* Conditional branching.
* Checkpointing.
* Partial success.
* Global execution budgets.
* Restricted agent tools.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M7-01 | Define workflow and step execution contracts |
| M7-02 | Implement versioned workflow definitions |
| M7-03 | Implement persistent WorkflowRun records |
| M7-04 | Implement workflow step execution records |
| M7-05 | Implement explicit workflow coordination |
| M7-06 | Implement typed intermediate workflow results |
| M7-07 | Implement conditional workflow branching |
| M7-08 | Implement safe checkpoint persistence |
| M7-09 | Implement workflow recovery from completed steps |
| M7-10 | Implement workflow-level execution budgets |
| M7-11 | Implement bounded parallel execution |
| M7-12 | Implement restricted agent tool registry |
| M7-13 | Implement tool execution validation |
| M7-14 | Implement Product Identification Agent |
| M7-15 | Integrate Search Planner into search workflow |
| M7-16 | Integrate product identification into search workflow |
| M7-17 | Implement partial-success workflow semantics |
| M7-18 | Implement workflow tracing and inspection |
| M7-19 | Establish multi-step workflow tests |
| M7-20 | Evaluate dedicated workflow engine adoption criteria |

### Reference Workflow

```mermaid
flowchart TD
    Intent[Validated Search Intent]
    Planner[Search Planner Agent]
    Strategy[Validate Strategy]
    Search[Marketplace Search]
    Filter[Deterministic Filtering]
    Verify[Early Availability Verification]
    Identify[Product Identification Agent]
    Validate[Validate Identification]
    Persist[Persist Accepted Results]
    Complete[Complete Workflow]
    Intent --> Planner
    Planner --> Strategy
    Strategy --> Search
    Search --> Filter
    Filter --> Verify
    Verify --> Identify
    Identify --> Validate
    Validate --> Persist
    Persist --> Complete
```

### Acceptance Criteria

* A workflow coordinates multiple deterministic and AI-assisted operations.
* Workflow progression is controlled by application code.
* Intermediate results use typed contracts.
* Agent outputs are validated before domain acceptance.
* Workflow execution is inspectable.
* Failed independent operations can produce partial success.
* Completed steps can be reused during recovery where safe.
* Execution budgets apply across the entire workflow.
* Agents cannot invoke unauthorized tools.
* Interrupted execution does not produce unintended duplicate business effects.

### Out of Scope

* General-purpose autonomous agent platform.
* Unrestricted agent-to-agent communication.
* Automatic adoption of a dedicated workflow engine.
* Complex human approval workflows unless required.

### Deliverable

The first production-oriented multi-agent search workflow.

## 13. M8 — Product and Deal Intelligence

### Goal

Transform marketplace observations into evidence-supported purchasing recommendations.

### Scope

* Canonical product knowledge.
* Product identification.
* Evidence provenance.
* Product research.
* Comparable market observations.
* Market valuation.
* Contextual deal assessment.
* Recommendation ranking.
* Final availability verification.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M8-01 | Implement canonical Product identity |
| M8-02 | Implement category-specific product attributes |
| M8-03 | Implement ProductIdentification assessments |
| M8-04 | Implement evidence provenance records |
| M8-05 | Implement product claim representation |
| M8-06 | Implement product knowledge retrieval |
| M8-07 | Implement product knowledge freshness policies |
| M8-08 | Implement Product Research Agent |
| M8-09 | Implement reusable research results |
| M8-10 | Implement comparable listing retrieval |
| M8-11 | Implement deterministic market comparison calculations |
| M8-12 | Implement MarketValuation representation |
| M8-13 | Implement valuation confidence and uncertainty |
| M8-14 | Implement Market Analysis Agent |
| M8-15 | Implement contextual DealAssessment |
| M8-16 | Implement Deal Evaluation Agent |
| M8-17 | Implement category-aware evaluation policies |
| M8-18 | Implement recommendation ranking |
| M8-19 | Implement final availability verification |
| M8-20 | Implement evidence-supported recommendation explanations |
| M8-21 | Establish product identification evaluations |
| M8-22 | Establish evidence grounding evaluations |
| M8-23 | Establish deal assessment evaluation dataset |

### Reference Workflow

```mermaid
flowchart TD
    Candidate[Relevant Listing]
    Identify[Identify Product]
    Knowledge{Reusable Knowledge Available?}
    Research[Product Research Agent]
    Market[Market Comparison]
    Assess[Deal Assessment]
    Verify[Final Availability Check]
    Eligible{Recommendation Eligible?}
    Recommend[Create Recommendation]
    Suppress[Record Suppression]
    Candidate --> Identify
    Identify --> Knowledge
    Knowledge -->|No| Research
    Knowledge -->|Yes| Market
    Research --> Market
    Market --> Assess
    Assess --> Verify
    Verify --> Eligible
    Eligible -->|Yes| Recommend
    Eligible -->|No| Suppress
```

### Acceptance Criteria

Recommendations include:

* Direct listing reference.
* Observed asking price.
* Relevant product identification.
* Constraint evaluation.
* Availability status.
* Verification timestamp.
* Explanation of purchasing value.
* Supporting evidence where available.
* Explicit uncertainty.

Additional requirements:

* Product research can be reused across listings.
* Asking prices remain distinguishable from completed transaction prices.
* Unsupported product claims are not represented as confirmed facts.
* Insufficient market data does not produce fabricated valuations.
* Final availability verification occurs according to freshness policy.
* Recommendation ranking respects mandatory constraints.
* Baseline intelligence quality is measured.

### Out of Scope

* Guaranteed product authenticity.
* Universal market valuation.
* Fully automated appraisal of every product category.
* Unrestricted external research.

### Deliverable

An intelligent purchasing recommendation pipeline.

## 14. M9 — MVP Operational Release

### Goal

Deliver the first version suitable for continuous personal use.

### Scope

* Self-hosted deployment.
* Continuous search monitoring.
* Recommendation retrieval or delivery.
* Basic feedback.
* Operational visibility.
* Backup and recovery.
* Initial product quality metrics.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M9-01 | Establish production-oriented Docker Compose configuration |
| M9-02 | Implement private application access controls |
| M9-03 | Configure production runtime roles |
| M9-04 | Implement recommendation retrieval interface |
| M9-05 | Implement basic notification delivery mechanism |
| M9-06 | Implement recommendation feedback recording |
| M9-07 | Implement operational health and readiness checks |
| M9-08 | Establish structured operational logging |
| M9-09 | Implement initial execution metrics |
| M9-10 | Establish database backup procedure |
| M9-11 | Validate database restoration |
| M9-12 | Configure initial buyer profile |
| M9-13 | Register initial real purchasing intentions |
| M9-14 | Conduct continuous-use validation |
| M9-15 | Establish initial product quality baseline |
| M9-16 | Document operational limitations |
| M9-17 | Publish MVP release notes |

### MVP Acceptance Scenario

The buyer creates a purchasing intention once.

Grail subsequently runs this cycle:

```mermaid
flowchart TD
    I[Buyer creates a purchasing intention once] --> S[Search periodically]
    S --> D[Discover new listings]
    D --> P[Normalize and persist observations]
    P --> C[Apply mandatory constraints]
    C --> ID[Identify products where possible]
    ID --> K[Reuse product knowledge; research only when needed]
    K --> E[Evaluate opportunities]
    E --> V[Verify observable availability]
    V --> R[Deliver recommendations; suppress duplicates]
    R --> F[Record feedback]
    F -->|next cycle| S
    S -.->|on temporary failure| X[Recover and resume] -.-> S
```

### Release Gate

The MVP is ready when:

* The complete workflow operates on at least one real source.
* Search intentions survive restarts.
* Scheduled execution requires no repeated manual prompting.
* Recommendations are accessible through at least one practical interface.
* Listing availability uncertainty is represented correctly.
* Execution failures are inspectable.
* Basic feedback is persistent.
* Backup and restoration procedures have been tested.
* Known critical security and data integrity defects are resolved.
* A proposed seven-day continuous-use validation period has been completed.

The validation period may be adjusted based on search frequency and observed operational behavior.

### Deliverable

Grail v0.1 — a usable personal product intelligence and monitoring system.

## 15. M10 — Autonomous Discovery

### Goal

Enable Grail to discover relevant products beyond explicit purchasing intentions.

### Scope

* Discovery objectives.
* Discovery Agent.
* Controlled exploration.
* Product and manufacturer discovery.
* Novelty assessment.
* Discovery candidate lifecycle.
* Candidate promotion.
* Autonomous execution budgets.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M10-01 | Implement discovery preferences and autonomy settings |
| M10-02 | Implement DiscoveryIntent |
| M10-03 | Implement DiscoveryCandidate |
| M10-04 | Implement discovery candidate lifecycle |
| M10-05 | Implement Discovery Agent |
| M10-06 | Implement bounded product category exploration |
| M10-07 | Implement manufacturer and product discovery |
| M10-08 | Implement novelty and relevance assessment |
| M10-09 | Implement discovery deduplication |
| M10-10 | Implement candidate promotion policies |
| M10-11 | Implement user approval for proposed search expansion |
| M10-12 | Implement autonomous discovery schedules |
| M10-13 | Implement discovery-specific execution budgets |
| M10-14 | Establish discovery evaluation dataset |
| M10-15 | Measure discovery usefulness through user feedback |

### Reference Discovery Workflow

```mermaid
flowchart TD
    Profile[Buyer Context]
    Objective[Discovery Objective]
    Explore[Discovery Agent]
    Candidates[Discovery Candidates]
    Research[Product Research]
    Relevance[Relevance and Novelty Evaluation]
    Policy{Promotion Allowed?}
    Search[Create Proposed Search Strategy]
    Review[Request User Review]
    Monitor[Marketplace Monitoring]
    Profile --> Objective
    Objective --> Explore
    Explore --> Candidates
    Candidates --> Research
    Research --> Relevance
    Relevance --> Policy
    Policy -->|Yes| Search
    Policy -->|Requires approval| Review
    Review -->|Approved| Search
    Search --> Monitor
```

### Acceptance Criteria

* Discovery can operate without a specific requested product.
* Discovery respects configured interests and exclusions.
* Execution budgets prevent unbounded exploration.
* Previously rejected candidates are not repeatedly proposed without justification.
* Discovered products include explanations of their relevance.
* Discovery does not create unrestricted search expansion.
* Candidate promotion respects user autonomy settings.
* Discovery quality can be measured through feedback.

### Deliverable

A proactive product discovery system.

## 16. M11 — Personalization and Inventory

### Goal

Improve recommendations using accumulated user feedback and ownership context.

### Scope

* Personal inventory.
* Preference inference.
* Feedback interpretation.
* Category-specific preferences.
* Compatibility awareness.
* Upgrade evaluation.
* Personalized ranking.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M11-01 | Implement OwnedItem domain model |
| M11-02 | Implement personal inventory management |
| M11-03 | Implement ownership status lifecycle |
| M11-04 | Implement category-specific preference scopes |
| M11-05 | Implement preference precedence rules |
| M11-06 | Implement structured feedback classification |
| M11-07 | Implement Preference Inference Agent |
| M11-08 | Implement preference inference review lifecycle |
| M11-09 | Implement inspectable inferred preferences |
| M11-10 | Implement recommendation ranking using buyer context |
| M11-11 | Implement ownership-aware recommendation suppression |
| M11-12 | Implement compatibility assessment |
| M11-13 | Implement replacement and upgrade evaluation |
| M11-14 | Establish personalization evaluation scenarios |
| M11-15 | Evaluate recommendation quality improvements |

### Acceptance Criteria

* The buyer can maintain an inventory of owned products.
* Recommendations account for relevant ownership information.
* Explicit preferences take precedence over inferred preferences.
* Inferred preferences are inspectable and correctable.
* Negative feedback does not automatically create permanent exclusions.
* Recommendations can distinguish useful upgrades from redundant purchases.
* Personalization changes can be evaluated against historical feedback.

### Deliverable

An increasingly personalized and ownership-aware product intelligence system.

## 17. M12 — External Interfaces

### Goal

Provide convenient access to Grail without duplicating business logic.

### Scope

* Telegram integration.
* MCP server.
* Optional web dashboard.
* Command-line utilities.
* Notification controls.

The exact interface order should follow actual user needs.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M12-01 | Define external interface requirements |
| M12-02 | Implement Telegram notification adapter |
| M12-03 | Implement Telegram search intention commands |
| M12-04 | Implement recommendation interaction actions |
| M12-05 | Implement natural language search management |
| M12-06 | Implement notification preferences |
| M12-07 | Implement MCP server foundation |
| M12-08 | Expose search management MCP tools |
| M12-09 | Expose recommendation retrieval MCP tools |
| M12-10 | Expose product knowledge MCP tools |
| M12-11 | Expose feedback MCP tools |
| M12-12 | Establish MCP authorization and tool boundaries |
| M12-13 | Implement operational CLI commands |
| M12-14 | Evaluate web dashboard requirements |

### Candidate MCP Capabilities

create_search_intent
update_search_intent
pause_search_intent
list_search_intents
request_search_execution
get_search_run
get_workflow_run
get_recommendations
get_listing
get_product_knowledge
get_price_history
submit_feedback
get_buyer_profile
propose_preference_update

MCP tools must reuse authorized application operations.

### Acceptance Criteria

* The buyer can manage searches through a convenient external interface.
* Recommendations can be delivered with actionable direct listing references.
* Feedback can be submitted without manually calling the REST API.
* External interfaces reuse application use cases.
* MCP tools expose bounded capabilities.
* External clients cannot bypass domain rules or execution policies.

### Deliverable

A conveniently accessible personal intelligence platform.

## 18. M13 — Operational Maturity

### Goal

Improve the system based on measured operational behavior.

### Scope

* Performance optimization.
* Additional marketplace adapters.
* Execution reliability.
* Cost management.
* Observability.
* Data retention.
* Security hardening.
* Deployment improvements.
* Evaluation automation.

### Candidate Issues

| ID | Issue |
| --- | --- |
| M13-01 | Analyze operational performance baseline |
| M13-02 | Identify database query bottlenecks |
| M13-03 | Optimize listing observation persistence |
| M13-04 | Implement data retention policies |
| M13-05 | Optimize product knowledge reuse |
| M13-06 | Implement model usage and cost reporting |
| M13-07 | Evaluate model routing improvements |
| M13-08 | Implement source-specific concurrency controls |
| M13-09 | Improve workflow recovery diagnostics |
| M13-10 | Expand automated agent evaluations |
| M13-11 | Establish model and prompt regression reports |
| M13-12 | Add validated marketplace integrations |
| M13-13 | Evaluate semantic retrieval requirements |
| M13-14 | Evaluate dedicated workflow engine requirements |
| M13-15 | Conduct security and trust-boundary review |
| M13-16 | Improve backup and disaster recovery procedures |
| M13-17 | Document operational maintenance procedures |

### Acceptance Criteria

Improvements must be supported by measurable evidence.

Potential measurements include:

* Reduced duplicate recommendations.
* Improved availability accuracy.
* Reduced model inference cost.
* Improved recommendation relevance.
* Reduced execution failure rate.
* Improved workflow recovery time.
* Improved source coverage.
* Reduced operational maintenance effort.

### Deliverable

A more reliable, efficient, maintainable, and measurable Grail deployment.

## 19. Release Strategy

| Release | Capability |
| --- | --- |
| v0.0.1 | Engineering foundation |
| v0.0.2 | Persistent search management |
| v0.0.3 | Deterministic search pipeline |
| v0.0.4 | First real marketplace integration |
| v0.0.5 | Reliable scheduled monitoring |
| v0.0.6 | Initial intelligence components |
| v0.0.7 | Multi-step agent orchestration |
| v0.0.8 | Product and deal intelligence |
| v0.1.0 | Operational MVP |
| v0.2.0 | Autonomous discovery |
| v0.3.0 | Advanced personalization |
| v0.4.0 | Expanded interaction interfaces |

Release identifiers are provisional capability labels. The package reports `0.1.0`; operational MVP delivery is tracked separately.

Releases should represent meaningful capability changes rather than arbitrary development intervals.

A stable v1.0 release should require explicit product and operational maturity criteria.

## 20. GitHub Project Management

### 20.1. Source of Truth

GitHub Issues represent actionable engineering work.

Milestones represent capability delivery.

Architecture Decision Records represent accepted architectural decisions and their rationale.

Project documentation represents the current intended system behavior.

Pull requests represent reviewable implementation changes.

Chat conversations and agent sessions are not authoritative project records.

### 20.2. Issue Types

| Type | Purpose |
| --- | --- |
| Feature | Introduce user-visible or application functionality |
| Infrastructure | Establish supporting technical capabilities |
| Spike | Investigate an unresolved technical question |
| ADR | Research and record an architectural decision |
| Bug | Correct unintended behavior |
| Refactor | Improve implementation without intended behavior changes |
| Documentation | Establish or update project knowledge |
| Evaluation | Measure intelligence or recommendation quality |
| Security | Address security requirements or risks |
| Operations | Improve deployment and operational behavior |

### 20.3. Labels

Candidate labels:

```text
type:feature
type:bug
type:refactor
type:spike
type:adr
type:documentation
type:infrastructure
type:evaluation
type:security
type:operations
area:domain
area:api
area:persistence
area:marketplace
area:execution
area:agents
area:models
area:discovery
area:recommendations
area:personalization
area:observability
area:testing
area:deployment
priority:p0
priority:p1
priority:p2
priority:p3
status:blocked
status:needs-design
status:needs-review
size:xs
size:s
size:m
size:l
```

Labels should remain useful and manageable.

The initial repository does not need every proposed label.

### 20.4. Project Board

Proposed workflow states:

Backlog → Ready → In Progress → Review → Done

Blocked work should retain its current workflow state and receive an explicit blocked indicator.

Only issues with sufficient context and acceptance criteria should enter Ready.

### 20.5. Issue Dependencies

Issues should identify:

* Blocking issues.
* Required architectural decisions.
* Required technical research.
* External prerequisites.

Dependencies should be recorded using native GitHub relationships where available.

Textual references may be used when native relationships are unavailable.

### 20.6. Issue Identifiers

Roadmap identifiers such as M3-08 are planning references.

Actual GitHub issue numbers are assigned by GitHub.

The roadmap must not assume that planning identifiers correspond to GitHub issue numbers.

## 21. Issue Template

Implementation issues should use the following structure.

```markdown
## Context
Explain why the issue exists.
Reference relevant product requirements, domain concepts,
architectural decisions, or existing behavior.
## Objective
Describe the intended outcome.
## Scope
- Required change.
- Required change.
- Required change.
## Out of Scope
- Explicitly excluded work.
## Acceptance Criteria
- [ ] Observable requirement.
- [ ] Observable requirement.
- [ ] Relevant automated tests.
## Technical Considerations
Relevant constraints, architectural boundaries,
failure scenarios, and implementation considerations.
## Dependencies
- Blocking issues or decisions.
## Validation
Describe how the result will be verified.
## Documentation
Identify documentation or ADR updates, if required.
```

Issues should define outcomes and constraints without unnecessarily prescribing implementation details.

## 22. Research Spike Template

```markdown
## Research Question
What uncertainty must be resolved?
## Context
Why does this uncertainty matter?
## Alternatives
Which approaches should be investigated?
## Evaluation Criteria
How will the alternatives be compared?
## Experiments
What practical validation is required?
## Constraints
What operational, legal, security, or resource
limitations apply?
## Deliverables
- Findings.
- Supporting evidence.
- Recommendation.
- Remaining risks.
- Follow-up issues or ADR.
## Completion Criteria
- [ ] Research question addressed.
- [ ] Evidence recorded.
- [ ] Recommendation documented.
- [ ] Remaining uncertainty explicitly identified.
```

A spike may conclude that no investigated option is currently viable.

Such a result is valid when supported by evidence.

## 23. Architecture Decision Record Template

Use the canonical [ADR template and lifecycle](adr/README.md#template). It covers status, date, context, drivers, alternatives, decision, rationale, consequences, validation, reconsideration criteria, and references. Accept proposals only through explicit review. Reserve ADRs for meaningful decisions.

## 24. Definition of Ready

An implementation issue is ready when:

* Its objective is understandable.
* Its scope is bounded.
* Acceptance criteria are verifiable.
* Relevant dependencies are identified.
* Blocking architectural questions are resolved.
* Expected validation is defined.
* The issue is small enough to produce a reviewable change.

Research issues may enter Ready with unresolved technical questions because resolving uncertainty is their intended outcome.

## 25. Definition of Done

An issue is complete when:

* Acceptance criteria are satisfied.
* Implementation follows applicable architectural decisions.
* Relevant automated tests are added or updated.
* Existing tests pass.
* Formatting, linting, and type checking pass.
* Error and failure behavior is addressed.
* No unrelated functionality is introduced.
* Required documentation is updated.
* Security and privacy implications are considered.
* The pull request is reviewed and merged.
* Remaining limitations are documented.

Agent-related issues additionally require:

* Typed input and output contracts.
* Explicit execution boundaries.
* Output validation.
* Appropriate model test doubles.
* Evaluation coverage where applicable.
* Prompt and model version traceability.
* Documented uncertainty and failure behavior.

A successful model response alone is not sufficient evidence that an agent feature is complete.

## 26. Pull Request Strategy

Pull requests should be:

* Focused on a bounded objective.
* Small enough for meaningful review.
* Linked to relevant issues.
* Supported by appropriate tests.
* Consistent with existing architectural decisions.

A pull request should communicate:

* What changed.
* Why it changed.
* How it was validated.
* Relevant architectural implications.
* Known limitations.
* Follow-up work.

Unrelated refactoring should generally be separated from functional changes.

## 27. AI-Assisted Development Workflow

Coding agents are expected to operate within explicit issue boundaries.

```mermaid
flowchart TD
    Issue[GitHub Issue]
    Context[Load Relevant Project Context]
    Plan[Implementation Plan]
    Review{Human Review Required?}
    Approval[Human Approval]
    Implement[Implementation Agent]
    Validate[Automated Validation]
    AgentReview[Independent Review]
    PR[Pull Request]
    Human[Human Review]
    Merge[Merge]
    Issue --> Context
    Context --> Plan
    Plan --> Review
    Review -->|Yes| Approval
    Review -->|No| Implement
    Approval --> Implement
    Implement --> Validate
    Validate --> AgentReview
    AgentReview --> PR
    PR --> Human
    Human --> Merge
```

### 27.1. Planning

The implementation agent should:

* Read the issue.
* Inspect relevant repository code.
* Read applicable architecture and domain documentation.
* Identify affected modules.
* Identify necessary tests.
* Identify unresolved questions.
* Propose a bounded implementation plan.

Architecturally significant changes require human review before implementation.

### 27.2. Implementation

The implementation agent should:

* Work within the approved scope.
* Follow repository conventions.
* Preserve module boundaries.
* Implement appropriate tests.
* Avoid unrelated changes.
* Avoid unnecessary dependencies.
* Record deviations from the plan.

### 27.3. Validation

Validation should include applicable:

* Formatting.
* Linting.
* Static type checking.
* Unit tests.
* Integration tests.
* Contract tests.
* Workflow tests.
* Agent evaluations.

Agents must distinguish executed validation from proposed or unexecuted validation.

### 27.4. Review

Review should evaluate:

* Correctness.
* Domain invariants.
* Architectural boundaries.
* Failure behavior.
* Security.
* Test quality.
* Maintainability.
* Scope compliance.

An independent review agent may assist human review.

AI review does not replace developer responsibility for accepting changes.

### 27.5. Knowledge Capture

Important decisions and discoveries should be recorded in durable project artifacts.

Examples:

* ADRs.
* Research reports.
* Issue comments.
* Updated documentation.
* Regression tests.
* Evaluation datasets.

Project knowledge must not exist exclusively in temporary agent context.

## 28. Engineering Quality Gates

### Foundation Gate

Required before substantial feature development:

* Reproducible environment.
* Passing CI.
* Basic test infrastructure.
* Core documentation.
* Development conventions.

### Integration Gate

Required before relying on an external source:

* Validated access method.
* Normalized contracts.
* Error classification.
* Representative fixtures.
* Operational limitations documented.

### Execution Gate

Required before unattended monitoring:

* Durable execution.
* Bounded retries.
* Duplicate protection.
* Recovery behavior.
* Observable failures.

### Intelligence Gate

Required before relying on AI-generated decisions:

* Structured contracts.
* Validation.
* Restricted tools.
* Execution budgets.
* Representative evaluations.
* Explicit uncertainty.

### Autonomy Gate

Required before autonomous discovery:

* User-defined boundaries.
* Controlled search expansion.
* Global execution limits.
* Candidate lifecycle.
* Feedback handling.
* Operational visibility.

### Release Gate

Required before continuous personal operation:

* Complete user workflow.
* Tested deployment.
* Backup and recovery.
* Private access controls.
* Operational monitoring.
* Known limitations documented.

## 29. Evaluation Roadmap

Evaluation capabilities should evolve alongside intelligence functionality.

| Stage | Evaluation Focus |
| --- | --- |
| M1 | Local model capabilities |
| M6 | Intent extraction and search planning |
| M7 | Agent coordination and product identification |
| M8 | Evidence grounding and deal assessment |
| M9 | Real-world recommendation relevance |
| M10 | Discovery usefulness |
| M11 | Personalization quality |
| M13 | Regression detection and operational efficiency |

Evaluation datasets should include:

* Successful representative cases.
* Ambiguous cases.
* Incomplete information.
* Conflicting requirements.
* Incorrect seller descriptions.
* Unknown product models.
* Misleading discounts.
* Stale listings.
* Unsupported claims.
* Prompt injection attempts.

Evaluation thresholds should be established after baseline measurements.

Changes should be compared against recorded baselines rather than arbitrary confidence scores.

## 30. Risk Management

| Risk | Priority | Response |
| --- | --- | --- |
| No viable marketplace data access | Critical | Investigate in M1 before committing to source implementation |
| Local model lacks required capabilities | High | Evaluate early and use explicit fallback policies |
| Overengineering execution infrastructure | High | Implement only demonstrated durability requirements |
| Excessive agent complexity | High | Introduce bounded agents incrementally |
| Unreliable availability verification | High | Validate source signals and freshness policies |
| Poor product identification | High | Preserve uncertainty and establish evaluations |
| Fabricated market valuations | High | Require comparable observations and explicit confidence |
| Excessive inference cost | Medium | Filter early and reuse product knowledge |
| Weak personalization | Medium | Collect structured feedback before advanced inference |
| Excessive notification volume | Medium | Apply deduplication and relevance policies |
| Project scope expansion | High | Maintain milestone boundaries and defer speculative features |
| Loss of accumulated product knowledge | High | Establish backup and restoration procedures |
| Dependency or framework lock-in | Medium | Preserve application-owned contracts |
| Development abandonment | Medium | Prioritize useful milestones and sustainable scope |

Risks should be reviewed at milestone boundaries.

## 31. Deferred Capabilities

The following capabilities are intentionally deferred until justified by measurable requirements.

* Microservices.
* Kubernetes.
* Distributed message brokers.
* Dedicated vector databases.
* General-purpose workflow engine development.
* Advanced semantic retrieval.
* Model fine-tuning.
* Multi-tenant infrastructure.
* Public marketplace functionality.
* Automated purchasing.
* Autonomous seller negotiation.
* Commercial affiliate integrations.
* Large-scale web crawling.
* Complex frontend architecture.
* Unrestricted agent delegation.
* Cross-market multi-listing bundle optimization.

Deferred does not mean prohibited.

Introducing a deferred capability requires a demonstrated use case and appropriate architectural review.

## 32. Milestone Review Process

At the end of each milestone, review:

### Product Outcome

* What new user capability exists?
* Does the capability solve the intended problem?
* Is the result useful independently of future milestones?

### Engineering Outcome

* Which architectural assumptions were validated?
* Which assumptions were invalidated?
* What technical debt was introduced?
* Are module boundaries still appropriate?

### Operational Outcome

* What failure modes were observed?
* What resources are consumed?
* What requires manual intervention?

### Intelligence Outcome

Where applicable:

* How did agents perform?
* Which model capabilities were insufficient?
* Which evaluation cases failed?
* Did the intelligence component provide measurable value?

### Planning Outcome

* Which upcoming issues remain relevant?
* Which issues should be removed or revised?
* Which new risks require investigation?
* Does the next milestone remain appropriate?

Milestone completion should result in a concise retrospective and updated roadmap where necessary.

## 33. Initial Execution Plan

### Execution Revision — 2026-12-17

The near-term sequence below refines (and takes precedence over) the original iteration outline
for the first release. It applies the project's own principles — working software first,
deterministic first, progressive complexity — to a single-operator reality, with "a genuinely
useful personal tool" as the tie-breaker when goals conflict. It does not change the long-term
milestone map (M1–M13) or the dependency graph in §4; it re-sequences and right-sizes the path to
a first useful release.

Guiding decisions (captured as ADRs):

* Deterministic adapters acquire listing facts; language models only interpret already-retrieved
  data. See ADR-0005. The staleness of a "let the model search" approach is structural, so it is
  not used for retrieval.
* PostgreSQL is the single primary store from the start. See ADR-0003.
* Execution starts minimal: one background process (scheduler + worker combined) with a durable
  jobs table and simple retry — no lease-based concurrent claiming, no `SKIP LOCKED`, no multiple
  workers until a second worker is actually justified. The full M5 machinery is deferred.
* The model-provider gateway supports local and remote OpenAI-compatible endpoints.
  [Spike 0002](spikes/0002-model-gateway-qwen.md) validates the initial implementation with
  Ollama/Qwen. The planned cloud-first intelligence rollout follows v1. Provider and model
  choices for those workflows remain subject to evaluation. See ARCHITECTURE §15.

First release target — v1 "Deterministic Monitor" (no AI):

Here, "v1" names the first useful monitor. The broader M9 MVP and its provisional release label are tracked separately in [product vision §11](PRODUCT_VISION.md#11-minimum-viable-product).

A single owner defines persistent searches; Grail runs them on a schedule against one real source
(OLX), deduplicates against history, and pushes only genuinely new or meaningfully changed
listings to Telegram. This corresponds to M2 + the deterministic core of M3 + M4 + a minimal slice
of M5, plus an early slice of Telegram delivery from M12. The AI milestones (M6–M8) are
intentionally deferred until this deterministic tool is working and used.

Revised near-term sequence:

## 1. Thin M0 — `uv`, Ruff, Pyright, pytest, and foundational ADRs. **Status update (2026-12-18):** FastAPI health app, settings, CI workflow, and development docs already exist. Keep that foundation.
## 2. OLX retrieval spike — the first real code after M0 and the gate on the Critical access risk:
   can real OLX listings be retrieved by permitted, maintainable means with stable identifiers,
   prices, and an availability signal? The spike is written to production quality and becomes the
   seed of the real adapter. If it fails, revisit product shape before building the pipeline.
   **Status update (2026-12-18):** [spike 0001](spikes/0001-olx-retrieval-feasibility.md)
   demonstrated detail retrieval. The tested adapter seed exists. [ADR-0009](adr/0009-initial-marketplace-integration.md)
   records the access decision and accepted ToS risk. Discovery, ongoing maintainability, and
   full availability verification remain build work.
## 3. v1 build — search intents and persistence (M2); normalization, stable listing identity,
   deduplication, observation history, and availability (deterministic core of M3); the real OLX
   adapter (M4); minimal single-loop execution and scheduling (reduced M5); Telegram push and a
   minimal REST surface behind application use cases.
## 4. After v1 — introduce intelligence deliberately (M6–M8): product identification, deal
   assessment, and evidence-supported recommendations, cloud-model-first behind the gateway.

Deferred detail decisions (resolved during the build, with code in hand rather than
speculatively): category-based discovery, broader OLX identity normalization and availability
verification (including active-to-sold transitions); the "meaningful change" rule that re-notifies
(new listing, price drop threshold, availability change); notification de-duplication and
suppression; default schedule frequency; Telegram private-chat binding; and retention of raw
source content and evidence.

### Original iteration outline

Historical planning context. The revised near-term sequence above takes precedence.
The first development iteration should remain deliberately small.

### Iteration 1 — Repository and Decisions

* Initialize the repository.
* Add core project documentation.
* Establish ADR conventions.
* Confirm primary implementation language.
* Confirm initial architectural style.
* Establish GitHub issue conventions.

### Iteration 2 — Application Foundation

* Initialize the Python project.
* Configure dependency management.
* Configure Ruff and Pyright.
* Establish pytest.
* Bootstrap FastAPI.
* Configure CI.

### Iteration 3 — Feasibility

* Investigate marketplace access.
* Validate local inference.
* Establish initial technical experiments.
* Record findings and decisions.

### Iteration 4 — First Domain Capability

* Configure persistence.
* Implement a minimal buyer profile.
* Implement search intentions.
* Establish lifecycle validation.
* Expose the first functional application endpoints.

Subsequent iterations should be planned using evidence from completed work.

## 34. Roadmap Governance

This roadmap should be reviewed when:

* A milestone is completed.
* A critical technical assumption is invalidated.
* A major architectural decision changes.
* Product requirements materially change.
* Operational experience reveals a new constraint.
* Evaluation results challenge the intended intelligence strategy.

The detailed backlog should be created incrementally.

Future milestones should remain capability-oriented until implementation approaches become sufficiently understood.

The project should avoid maintaining a large speculative backlog of implementation details that may become obsolete.

## 35. Roadmap North Star

Build a useful system first.

Make it reliable.

Introduce intelligence deliberately.

Measure its quality.

Increase autonomy only when the system can remain observable, controllable, and trustworthy.

Every milestone should move Grail closer to becoming a persistent personal product intelligence system without sacrificing maintainability or engineering clarity.
