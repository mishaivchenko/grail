# Grail — System Architecture

[Documentation map](README.md) · [Visual overview](diagrams/grail-overview.html)

> Target architecture. See [local development](DEVELOPMENT.md) for the executable subset and [roadmap §33](ROADMAP.md#33-initial-execution-plan) for reduced first-monitor scope.

**Jump to:** [Technology Stack](#5-technology-stack) · [Runtime Architecture](#7-runtime-architecture) · [Dependency Rules](#10-dependency-rules) · [Execution Architecture](#12-execution-architecture) · [Testing Strategy](#23-testing-strategy) · [Repository Structure](#24-repository-structure) · [Architecture Decision Records](#28-architecture-decision-records) · [Open Architectural Questions](#30-open-architectural-questions)

| Metadata | Value |
| --- | --- |
| Version | 0.1.0 |
| Status | Draft |
| Last updated | 2026-12-18 |
| Related documents | PRODUCT_VISION.md, DOMAIN_MODEL.md, adr/README.md |
| Architecture style | Modular Monolith |
| Deployment strategy | Self-hosted first |

## 1. Purpose

This document defines the architectural direction of Grail.

It establishes system boundaries, component responsibilities, dependency rules, execution semantics, technology choices, and engineering principles.

The architecture must support incremental development from a reliable personal marketplace monitoring system toward an intelligent, autonomous product discovery platform.

The document describes the intended architectural direction rather than requiring every component to be implemented in the initial release.

Individual architectural decisions and their rationale should be maintained as Architecture Decision Records.

## 2. Architecture Drivers

### 2.1. Functional Drivers

The architecture must support:

* Persistent purchasing intentions.
* Periodic and manually triggered searches.
* Multiple marketplace integrations.
* Listing normalization and deduplication.
* Historical market observations.
* Product identification and research.
* Availability verification.
* Personalized deal assessment.
* Agent-assisted discovery.
* Configurable notification delivery.
* Feedback-driven personalization.
* Local and remote language models.
* Traceable workflow execution.

### 2.2. Quality Attributes

| Attribute | Architectural Objective |
| --- | --- |
| Reliability | Recover from external failures without losing business state |
| Maintainability | Preserve clear module responsibilities and dependency boundaries |
| Extensibility | Add marketplaces, models, agents, and interfaces incrementally |
| Observability | Explain what the system executed and why |
| Testability | Validate business rules independently of external systems |
| Data integrity | Preserve historical observations and assessment context |
| Reproducibility | Preserve inputs, versions, and execution evidence |
| Cost efficiency | Avoid unnecessary model calls and repeated research |
| Security | Treat external content and AI-generated output as untrusted |
| Privacy | Support local processing and controlled external disclosure |
| Portability | Avoid unnecessary infrastructure and provider dependencies |

### 2.3. Initial Operational Constraints

The initial system is expected to:

* Serve a single primary user.
* Run on self-hosted hardware.
* Operate with limited infrastructure resources.
* Integrate unreliable external information sources.
* Support both local and cloud-based inference.
* Recover from application restarts and temporary connectivity failures.
* Be maintained by a small number of developers.

Commercial-scale infrastructure is not an initial requirement.

## 3. Architectural Principles

### 3.1. Modular Monolith First

Grail will initially be implemented as a modular monolith (accepted decision — see ADR-0002 in docs/adr/).

Business capabilities will be separated into logical modules with explicit interfaces.

Multiple runtime processes may execute different responsibilities while sharing the same codebase and persistence infrastructure.

A modular monolith does not require a single operating system process.

Microservices may be introduced only when justified by measurable operational or organizational requirements.

### 3.2. Deterministic First

Deterministic software should be preferred whenever a task can be solved reliably without language models.

Examples include:

* Scheduling.
* Deduplication.
* Monetary calculations.
* State transitions.
* Persistence.
* Retry policies.
* Constraint enforcement.
* Notification suppression.
* Availability freshness calculation.

AI should be used primarily for tasks involving ambiguity, interpretation, semantic reasoning, and incomplete information.

### 3.3. Explicit Orchestration

Complex processes must be represented as explicit workflows.

Workflow progression must not depend exclusively on an unconstrained language model deciding what to do next.

The application controls:

* Workflow lifecycle.
* Execution boundaries.
* Retry policies.
* Resource budgets.
* Failure handling.
* Domain state transitions.
* Authorization of side effects.

Agents may make bounded decisions within an explicitly defined execution context.

### 3.4. Domain Independence

Core business rules must remain independent of:

* HTTP frameworks.
* Database implementations.
* Marketplace adapters.
* Language model providers.
* Agent frameworks.
* Workflow engines.
* Notification channels.

### 3.5. Evidence-Based Intelligence

AI-generated conclusions must reference available evidence when factual claims are required.

The system must distinguish:

* External observations.
* User-provided information.
* Deterministic calculations.
* AI-generated interpretations.
* Accepted domain decisions.

### 3.6. Progressive Complexity

Architectural complexity must follow demonstrated requirements.

The system should not introduce distributed infrastructure, specialized databases, or complex orchestration engines merely because they may become useful in the future.

### 3.7. Failure Isolation

Failures in external systems must remain isolated whenever possible.

A failed marketplace query should not invalidate successful results from other sources.

A failed model invocation should not corrupt previously accepted domain state.

### 3.8. Human-Controlled Autonomy

Autonomous behavior must remain bounded by explicit user policies.

Agents must not independently expand their permissions, purchasing authority, execution budgets, or access to external systems.

## 4. System Context

```mermaid
flowchart LR
    User[Buyer]
    subgraph Grail
        API[Application API]
        Core[Domain and Application]
        Execution[Execution Runtime]
        Intelligence[AI Intelligence]
        Storage[(Persistent Storage)]
    end
    User --> API
    API --> Core
    Core --> Storage
    Core --> Execution
    Execution --> Intelligence
    Execution --> Storage
    Execution --> Marketplaces[Marketplaces and Retailers]
    Intelligence --> LocalModels[Local Model Runtime]
    Intelligence --> CloudModels[Cloud Model Providers]
    Intelligence --> Research[External Research Sources]
    Execution --> Notifications[Notification Channels]
    Notifications --> User
```

Grail acts as an intelligence and monitoring layer.

It does not own external marketplace transactions, seller accounts, payments, or product fulfillment.

## 5. Technology Stack

Python and PostgreSQL are accepted decisions ([ADR-0001](adr/0001-primary-language.md), [ADR-0003](adr/0003-primary-persistence.md)). Python 3.13, uv, FastAPI, Pydantic settings, Uvicorn, pytest, Ruff, and Pyright are configured. HTTPX is a test dependency. PostgreSQL and other integrations are planned. The table describes the target stack. [pyproject.toml](../pyproject.toml) and [uv.lock](../uv.lock) define installed dependencies.

| Concern | Proposed Technology |
| --- | --- |
| Primary language | Python |
| Python runtime | Python 3.13, subject to compatibility validation |
| Package and environment management | uv |
| HTTP API | FastAPI |
| Data validation | Pydantic v2 |
| Application configuration | pydantic-settings |
| Persistence | PostgreSQL |
| Database access | SQLAlchemy 2.x |
| Database migrations | Alembic |
| HTTP integrations | HTTPX |
| Browser automation | Playwright |
| Agent framework | PydanticAI |
| Initial workflow orchestration | Explicit Python workflows |
| Durable execution | PostgreSQL-backed execution records and job queue |
| Local inference | Provider adapter for the available local model runtime |
| Remote inference | Provider-specific adapters |
| Structured logging | structlog |
| Distributed tracing | OpenTelemetry |
| Testing | pytest |
| Integration testing | Testcontainers |
| Formatting and linting | Ruff |
| Static type checking | Pyright |
| CI | GitHub Actions |
| Deployment | Docker Compose |
| Future agent interface | MCP |

Existing dependencies are locked in [uv.lock](../uv.lock). Validate and lock additional dependencies when introduced.

Framework selection must remain subject to compatibility, maintenance, licensing, and operational requirements.

## 6. Logical Architecture

```mermaid
flowchart TB
    subgraph Interfaces
        REST[REST API]
        CLI[CLI]
        MCP[MCP - Future]
        Bot[Messaging Interface - Future]
    end
    subgraph Application
        Commands[Application Commands]
        Queries[Application Queries]
        UseCases[Application Use Cases]
    end
    subgraph Domain
        Buyer[Buyer Context]
        Search[Search Management]
        Listings[Marketplace Intelligence]
        Products[Product Intelligence]
        Deals[Deal Intelligence]
        Discovery[Discovery]
        Recommendations[Recommendations]
        Monitoring[Monitoring]
    end
    subgraph Execution
        Scheduler[Scheduler]
        Queue[Job Queue]
        Workers[Workers]
        Workflows[Workflow Coordinator]
    end
    subgraph Intelligence
        Agents[Specialized Agents]
        Models[Model Gateway]
        Tools[Agent Tools]
        Evals[Evaluation Framework]
    end
    subgraph Infrastructure
        DB[(PostgreSQL)]
        Sources[Marketplace Adapters]
        Providers[Model Providers]
        Delivery[Notification Adapters]
    end
    Interfaces --> Application
    Application --> Domain
    Application --> Execution
    Execution --> Application
    Execution --> Intelligence
    Intelligence --> Tools
    Intelligence --> Models
    Infrastructure -. Implements ports .-> Application
    Infrastructure -. Implements ports .-> Execution
    Infrastructure -. Implements ports .-> Intelligence
```

The diagram describes logical runtime collaboration.

Source-code dependencies must follow the dependency rules defined in this document.

## 7. Runtime Architecture

The target design has three logical runtime roles. The first monitor combines scheduler and worker in one process, as scoped in [roadmap §33](ROADMAP.md#33-initial-execution-plan).

### 7.1. API Process

Responsibilities:

* Accept user commands.
* Expose application queries.
* Validate transport-level input.
* Manage search intentions and buyer preferences.
* Request workflow execution.
* Expose execution status and historical results.

The API must not perform long-running marketplace searches or AI research synchronously within HTTP requests.

### 7.2. Scheduler Process

Responsibilities:

* Identify due monitoring instructions.
* Create scheduled execution requests.
* Prevent unintended duplicate scheduling.
* Apply scheduling policies.
* Recover missed execution opportunities according to policy.

The scheduler must not execute marketplace searches or AI agents directly.

### 7.3. Worker Process

Responsibilities:

* Claim eligible jobs.
* Execute workflows.
* Coordinate marketplace operations.
* Invoke intelligence components.
* Persist execution progress.
* Apply retry and cancellation policies.
* Produce business results through application use cases.

Multiple workers may eventually operate concurrently.

### 7.4. Deployment Topology

```mermaid
flowchart TB
    User[User or External Client]
    subgraph Host["Self-hosted Host"]
        API[API Process]
        Scheduler[Scheduler Process]
        Worker[Worker Process]
        DB[(PostgreSQL)]
    end
    Local[Local Inference Runtime]
    Remote[Remote Model Providers]
    Sources[External Sources]
    User --> API
    API --> DB
    Scheduler --> DB
    Worker --> DB
    Worker --> Local
    Worker --> Remote
    Worker --> Sources
```

All runtime roles may initially share a single container image with different entry points.

A development configuration may combine roles within a single process where this does not compromise correctness.

## 8. Module Boundaries

### 8.1. Buyer Context

Owns:

* Buyer profiles.
* Explicit preferences.
* Inferred preference proposals.
* Default constraints.
* Personal inventory.

Provides buyer context to search and recommendation use cases.

### 8.2. Search Management

Owns:

* Search intentions.
* Search strategies.
* Search queries.
* Search lifecycle rules.
* Search result associations.

Does not implement marketplace-specific communication.

### 8.3. Marketplace Intelligence

Owns:

* Source definitions.
* Listing identity.
* Listing observations.
* Availability observations.
* Listing relationships.
* Normalization policies.

Marketplace-specific extraction and communication belong to integration adapters.

### 8.4. Product Intelligence

Owns:

* Canonical product identity.
* Product variants.
* Product identification.
* Product claims.
* Evidence references.
* Product knowledge revisions.

### 8.5. Deal Intelligence

Owns:

* Market valuations.
* Purchasing opportunities.
* Deal assessments.
* Constraint evaluation.
* Assessment policies.

### 8.6. Discovery

Owns:

* Discovery objectives.
* Discovery candidates.
* Promotion rules.
* Autonomous exploration boundaries.

### 8.7. Recommendations

Owns:

* Recommendation eligibility.
* Ranking policies.
* Recommendation lifecycle.
* Recommendation deduplication.

### 8.8. Monitoring

Owns:

* Watches.
* Scheduling policies.
* Monitoring conditions.
* Notification requests.

### 8.9. Feedback

Owns:

* Recorded user interactions.
* Feedback classification.
* Preference inference proposals.

### 8.10. Execution Management

Owns:

* Job execution records.
* Workflow runs.
* Workflow step state.
* Execution attempts.
* Agent execution metadata.
* Operational cancellation and retry state.

Execution management must not become the owner of unrelated business entities.

## 9. Internal Module Architecture

Modules may use a pragmatic layered structure.

```text
module/
├── domain/
├── application/
├── infrastructure/
└── public.py
```

### Domain

Contains:

* Entities.
* Value objects.
* Domain policies.
* Business invariants.
* Domain-specific exceptions.
* Domain events where justified.

### Application

Contains:

* Use cases.
* Commands and queries.
* Application services.
* Repository ports.
* Integration ports.
* Transaction boundaries.
* Application result models.

### Infrastructure

Contains:

* Persistence implementations.
* ORM mappings.
* External adapters.
* Technical serialization.
* Framework-specific implementations.

### Public Interface

Defines the operations and data contracts that other modules may consume.

Internal module structures should remain proportional to actual complexity.

Simple modules do not require every architectural layer to exist as a separate directory.

## 10. Dependency Rules

### 10.1. Core Rules

1. Domain code must not import infrastructure implementations.
2. Application code may depend on domain concepts and declared ports.
3. Infrastructure code implements application-defined ports.
4. Transport interfaces invoke application use cases.
5. Workflows coordinate public application operations.
6. Agents communicate through bounded tools and typed contracts.
7. Cross-module dependencies must use public interfaces.
8. Modules must not directly modify another module’s persistence models.
9. Circular module dependencies are prohibited.
10. Framework-specific objects must not leak into core domain contracts.

### 10.2. Dependency Direction

```mermaid
flowchart TD
    Bootstrap[Composition Root]
    Transport[Transport Interfaces]
    Infrastructure[Infrastructure]
    Workflows[Workflow Implementations]
    Application[Application Layer]
    Domain[Domain Layer]
    Bootstrap --> Transport
    Bootstrap --> Infrastructure
    Bootstrap --> Workflows
    Transport --> Application
    Workflows --> Application
    Infrastructure --> Application
    Application --> Domain
```

### 10.3. Dependency Injection

Dependencies should be supplied explicitly.

The application should use constructor or function injection where appropriate.

Python Protocols may define structural interfaces for application ports.

A dedicated dependency injection framework is not an initial requirement.

Object construction and infrastructure wiring should be centralized within composition roots.

## 11. Persistence Architecture

### 11.1. Primary Database

PostgreSQL is the primary persistent storage system, fixed by an accepted decision (see ADR-0003 in docs/adr/).

It should initially store:

* Buyer profiles.
* Search intentions.
* Search strategies.
* Listings.
* Listing observations.
* Availability observations.
* Product knowledge.
* Assessments.
* Recommendations.
* Monitoring instructions.
* Execution records.
* Feedback.

A single database is sufficient for the initial architecture.

Logical module ownership should be maintained even when modules share the same database.

### 11.2. Data Access

SQLAlchemy 2.x will provide database access.

Alembic will manage schema migrations.

Persistence models should be separated from domain models when their responsibilities materially differ.

The system should avoid unnecessary mapping layers for trivial data structures.

### 11.3. Transactions

Application use cases define transaction boundaries.

Transactions should be short-lived.

Database transactions must not remain open while waiting for:

* Marketplace HTTP responses.
* Browser automation.
* Language model responses.
* Long-running research.
* User confirmation.

External operations and database mutations should be coordinated through explicit workflow steps.

### 11.4. Historical Data

Historical observations and assessments should be append-oriented.

Current-state projections may be maintained to support efficient queries.

This approach does not imply event sourcing.

Historical records must preserve the context required to understand earlier decisions.

### 11.5. Structured and Flexible Data

Stable domain attributes should use explicit relational columns.

JSONB may be used for:

* Category-specific product attributes.
* Source-specific metadata.
* Structured agent outputs.
* Execution metadata.
* Versioned configuration snapshots.

JSONB should not replace relational modeling for core identities, lifecycle state, or important consistency constraints.

### 11.6. Data Integrity

Database-level constraints should enforce applicable invariants.

Examples:

* Unique source listing identities.
* Valid foreign key relationships.
* Required monetary currency.
* Unique logical execution keys.
* Prevention of duplicate recommendation effects.

Application-level validation complements rather than replaces database constraints.

### 11.7. Data Retention

Retention policies should distinguish:

* Business history.
* Raw source content.
* Agent inputs and outputs.
* Operational logs.
* Execution traces.
* Temporary artifacts.

Retention periods should be determined through operational experience and source-specific restrictions.

## 12. Execution Architecture

First monitor scope: durable jobs, one background loop, and simple retry. Leases, `SKIP LOCKED`, and multiple workers are deferred until justified. See [ADR-0003](adr/0003-primary-persistence.md) and [roadmap §33](ROADMAP.md#33-initial-execution-plan).

### 12.1. Execution Concepts

The architecture distinguishes four execution concepts.

| Concept | Responsibility |
| --- | --- |
| Schedule | Determines when execution becomes eligible |
| Job | Represents a unit of work available to workers |
| Workflow Run | Represents a logical coordinated execution |
| Step Attempt | Represents an attempt to perform a workflow operation |

A scheduled search may create a job that starts or resumes a workflow run.

A workflow run may contain multiple steps and execution attempts.

### 12.2. Initial Job Queue

The initial implementation should use PostgreSQL-backed durable jobs.

Candidate job attributes:

* Job identity.
* Job type.
* Payload reference.
* Idempotency key.
* Priority.
* Availability time.
* Execution status.
* Attempt count.
* Lease owner.
* Lease expiration.
* Creation time.
* Completion time.
* Failure metadata.

Concurrent job claiming may use PostgreSQL row-level locking with FOR UPDATE SKIP LOCKED.

Job claiming must occur within a short transaction.

Long-running execution occurs outside the claim transaction.

### 12.3. Worker Leases

Workers should claim jobs using time-limited leases.

A lease enables recovery when a worker:

* Crashes.
* Loses connectivity.
* Is terminated.
* Becomes unresponsive.

Long-running jobs may renew their leases.

Expired jobs may become eligible for recovery.

Lease ownership must be validated before committing execution results where concurrent recovery could produce conflicting effects.

### 12.4. Delivery Semantics

The execution system should assume at-least-once processing.

Exactly-once execution is not an initial guarantee.

Correctness should rely on:

* Idempotent application operations.
* Stable logical operation identifiers.
* Database uniqueness constraints.
* Explicit execution state.
* Safe retry behavior.

### 12.5. Scheduling Semantics

The scheduler should support:

* Periodic execution.
* Manual execution requests.
* Search priorities.
* Paused monitoring.
* Execution windows.
* Time zone-aware schedules.

The initial system should coalesce missed periodic runs rather than replay every missed interval after downtime.

Overlapping execution of the same search intention should be prevented by default unless explicitly supported.

### 12.6. Retry Policies

Retries should depend on failure classification.

| Failure | Default Handling |
| --- | --- |
| Temporary network failure | Retry with backoff |
| Rate limiting | Respect source-specific retry guidance |
| Temporary model failure | Retry within execution budget |
| Invalid credentials | Stop and surface configuration error |
| Unsupported source response | Record failure and investigate |
| Invalid structured output | Bounded validation retry |
| Domain invariant violation | Reject without automatic retry |
| Cancelled operation | Stop execution |
| CAPTCHA or access restriction | Record blocked state and apply source policy |

Retry policies should support bounded exponential backoff and jitter where appropriate.

### 12.7. Cancellation

Cancellation should be cooperative.

Workers should check cancellation state at safe execution boundaries.

Cancellation must not imply rollback of previously committed business observations.

Already completed external operations may not be reversible.

### 12.8. Workflow Engine Evolution

The initial implementation should use explicit Python workflows and a minimal durable execution mechanism.

A dedicated workflow engine may be adopted when requirements justify it.

Potential candidates include:

* Temporal.
* Other durable workflow execution platforms.
* A stateful graph-based orchestration framework.

The decision should consider:

* Long-running workflows.
* Durable timers.
* Human approval.
* Complex branching.
* Workflow versioning.
* Recovery semantics.
* Operational overhead.
* Development complexity.

Grail must not attempt to build a general-purpose workflow engine as part of its initial scope.

## 13. Workflow Architecture

### 13.1. Workflow Responsibilities

A workflow coordinates a business process across application operations and external integrations.

A workflow may:

* Execute deterministic operations.
* Invoke specialized agents.
* Branch based on validated results.
* Execute independent steps concurrently.
* Apply execution budgets.
* Persist intermediate results.
* Retry failed operations.
* Produce partial results.
* Request human input.

A workflow must not bypass domain invariants.

### 13.2. Initial Search Workflow

```mermaid
flowchart TD
    Start[Load Search Intent]
    Validate[Validate Execution Eligibility]
    Strategy[Resolve Search Strategy]
    Search[Execute Marketplace Queries]
    Normalize[Normalize Listings]
    Persist[Persist Observations]
    Filter[Apply Deterministic Filters]
    Verify[Verify Candidate Availability]
    Assess[Assess Candidate Relevance]
    Recommend[Create Eligible Recommendations]
    Complete[Complete Search Run]
    Start --> Validate
    Validate --> Strategy
    Strategy --> Search
    Search --> Normalize
    Normalize --> Persist
    Persist --> Filter
    Filter --> Verify
    Verify --> Assess
    Assess --> Recommend
    Recommend --> Complete
```

The first version may use manually defined search strategies and deterministic relevance assessment.

AI components should be introduced incrementally.

### 13.3. Intelligent Search Workflow

```mermaid
flowchart TD
    Intent[Search Intent]
    Planner[Search Planner Agent]
    Strategy[Validated Search Strategy]
    Collect[Marketplace Collection]
    Normalize[Normalization and Deduplication]
    Filter[Hard Constraint Filtering]
    VerifyEarly[Early Availability Check]
    Identify[Product Identification Agent]
    Knowledge{Sufficient Product Knowledge?}
    Research[Product Research Agent]
    Market[Market Analysis]
    Assess[Deal Assessment]
    VerifyFinal[Final Availability Check]
    Eligibility[Recommendation Policy]
    Notify[Persist and Notify]
    Intent --> Planner
    Planner --> Strategy
    Strategy --> Collect
    Collect --> Normalize
    Normalize --> Filter
    Filter --> VerifyEarly
    VerifyEarly --> Identify
    Identify --> Knowledge
    Knowledge -->|No| Research
    Knowledge -->|Yes| Market
    Research --> Market
    Market --> Assess
    Assess --> VerifyFinal
    VerifyFinal --> Eligibility
    Eligibility --> Notify
```

The workflow should avoid expensive research for listings that fail inexpensive deterministic checks.

Product research should be reused across compatible search executions.

### 13.4. Partial Success

A workflow may complete partially when independent operations fail.

For example:

* OLX search succeeds.
* Shafa search fails.
* Retailer search succeeds.

Successful observations remain valid.

The execution result should communicate incomplete source coverage.

### 13.5. Checkpointing

Long-running workflows may persist completed step results.

Checkpointing should allow execution to resume from a safe boundary after interruption.

Checkpoint persistence must include sufficient input and version context.

Re-executing a completed step must not create unintended duplicate business effects.

## 14. Agent Architecture

### 14.1. Agent Definition

An agent is a bounded intelligence component that uses a language model and optionally approved tools to produce a validated result.

An agent is not:

* A general-purpose background process.
* A database owner.
* A scheduler.
* An unrestricted autonomous actor.
* A replacement for application services.

### 14.2. Agent Responsibilities

| Agent | Responsibility |
| --- | --- |
| Intent Interpretation | Convert natural language into a proposed structured search intention |
| Search Planner | Generate candidate products, sources, and search queries |
| Product Identification | Identify products and variants from incomplete listing information |
| Product Research | Collect and interpret product evidence |
| Market Analysis | Interpret comparable market observations |
| Deal Evaluation | Evaluate qualitative aspects of a purchasing opportunity |
| Discovery | Explore relevant unfamiliar products and manufacturers |
| Preference Inference | Propose preference updates based on feedback |

Not every responsibility requires a separate agent implementation.

Responsibilities may initially be implemented as focused model-assisted operations.

### 14.3. Agent Contracts

Every agent should define:

* Stable agent identity.
* Agent version.
* Typed input model.
* Typed output model.
* Allowed tools.
* Model selection policy.
* Prompt version.
* Execution limits.
* Validation rules.
* Failure behavior.

Agents should return structured outputs rather than relying exclusively on unstructured text.

### 14.4. Agent Execution Boundary

```mermaid
flowchart LR
    Workflow[Workflow]
    Input[Typed Input]
    Agent[Agent Runtime]
    Model[Language Model]
    Tools[Approved Tools]
    Output[Structured Proposal]
    Validation[Validation]
    UseCase[Application Use Case]
    Domain[Domain State]
    Workflow --> Input
    Input --> Agent
    Agent --> Model
    Agent --> Tools
    Agent --> Output
    Output --> Validation
    Validation --> UseCase
    UseCase --> Domain
```

Agent outputs must be validated before becoming accepted domain decisions.

### 14.5. Agent Tools

Tools should expose narrow capabilities.

Examples:

* Retrieve product knowledge.
* Retrieve listing observations.
* Search approved research sources.
* Retrieve market comparisons.
* Retrieve relevant buyer preferences.
* Calculate deterministic values.
* Propose a search strategy.

Tools must not expose unrestricted:

* Database access.
* Shell execution.
* Filesystem access.
* Network access.
* Credential access.
* Domain mutation.

Mutating tools, when required, must invoke authorized application operations.

### 14.6. Agent Autonomy Levels

Grail may support progressively increasing autonomy.

| Level | Behavior |
| --- | --- |
| L0 | Deterministic execution without model assistance |
| L1 | Single bounded model invocation |
| L2 | Tool-assisted agent with bounded execution |
| L3 | Explicit multi-agent workflow |
| L4 | Policy-constrained autonomous discovery |

The initial implementation should focus on L1 and L2.

Higher autonomy levels require demonstrated reliability and operational controls.

### 14.7. Multi-Agent Coordination

Agents should normally communicate through typed workflow results.

Direct agent-to-agent delegation may be introduced when it provides measurable value.

The default architecture should avoid unrestricted agent conversations and recursive delegation.

The workflow coordinator remains responsible for global execution state and budgets.

## 15. Model Integration

### 15.1. Model Gateway

Application intelligence components should use a provider-independent model integration boundary.

The current [gateway](../src/grail/models/gateway.py) exposes text generation, parsed JSON
output, and tool-call proposals. The OpenAI-compatible adapter was validated against Ollama/Qwen
in [spike 0002](spikes/0002-model-gateway-qwen.md). [ADR-0007](adr/0007-model-integration-boundary.md)
requires caller-side schema validation and deterministic tool execution. Routing, budgets,
fallback, and application intelligence workflows remain planned.

The gateway should support capabilities required by actual agents.

Potential capabilities include:

* Structured generation.
* Tool calling.
* Text generation.
* Image understanding.
* Streaming.
* Usage reporting.
* Timeout configuration.

Not all models or providers support every capability.

### 15.2. Model Providers

The system should support local and remote inference through explicit adapters.

Initial candidates include:

* A local runtime exposing the user’s available model.
* OpenAI-compatible inference endpoints where supported.
* Anthropic model endpoints.
* Other compatible model providers.

The first implemented backend targets OpenAI-compatible endpoints, with local Ollama/Qwen
defaults. Other models, including Kimi, require separate capability validation.

The system must not assume that every local model supports reliable structured output, tool calling, or multimodal input.

### 15.3. Model Routing

Model selection should be based on:

* Required capabilities.
* Task complexity.
* Privacy requirements.
* Latency.
* Availability.
* Execution cost.
* Evaluation results.

Example routing:

| Task | Candidate Strategy |
| --- | --- |
| Basic classification | Local model |
| Query expansion | Local model |
| Structured extraction | Validated local or remote model |
| Complex product research | Higher-capability model |
| Ambiguous product identification | Multimodal model |
| High-confidence deterministic calculation | No model |

Model routing should initially use explicit configuration rather than an autonomous model-selection agent.

### 15.4. Execution Budgets

Agent executions should support configurable limits.

Potential limits include:

* Maximum model requests.
* Maximum tool calls.
* Maximum input tokens.
* Maximum output tokens.
* Maximum execution duration.
* Maximum research depth.
* Maximum estimated monetary cost.

Budget exhaustion should produce an explicit execution outcome.

### 15.5. Model Fallback

Fallback models may be configured for temporary provider failures.

Fallback must respect:

* Privacy policies.
* Required model capabilities.
* Cost limits.
* Output validation requirements.

Fallback must not silently send local-only data to a remote provider.

## 16. Marketplace Integration Architecture

### 16.1. Source Adapter Boundary

Each supported marketplace or retailer should have an independent adapter.

The initial [OLX adapter seed](../src/grail/adapters/olx/README.md) fetches listing details
and parses JSON-LD into typed observations. Category-page retrieval is available as raw HTML.
Listing discovery and the integrated search pipeline remain planned. The access envelope
and accepted ToS risk are recorded in [ADR-0009](adr/0009-initial-marketplace-integration.md).

The adapter translates source-specific behavior into normalized application contracts.

Potential capabilities:

* Search.
* Listing retrieval.
* Availability verification.
* Pagination.
* Product metadata retrieval.

Adapters should declare their supported capabilities explicitly.

### 16.2. Source Access Strategy

Source access methods should be selected according to:

* Platform permissions.
* Official API availability.
* Supported feeds and notifications.
* Publicly accessible information.
* Data quality.
* Operational reliability.
* Maintenance cost.

Browser automation should be used only where appropriate and permitted.

Marketplace access feasibility must be validated before committing to a specific integration.

### 16.3. Normalized Contracts

Marketplace adapters should return typed observations containing:

* Source identity.
* External listing identity.
* Canonical URL.
* Observation timestamp.
* Title.
* Description.
* Price and currency.
* Condition information.
* Availability information.
* Relevant source metadata.

Adapters should not return ORM entities or modify business state directly.

### 16.4. Source Isolation

Each adapter should have independent:

* Timeouts.
* Rate limits.
* Retry policies.
* Error classification.
* Capability configuration.
* Operational metrics.

A failure in one adapter must not prevent other adapters from operating.

### 16.5. Browser Automation

Playwright is proposed for integrations that require browser interaction.

Browser automation should:

* Use bounded concurrency.
* Enforce operation timeouts.
* Close resources reliably.
* Distinguish blocked access from unavailable listings.
* Avoid unnecessary browser execution when HTTP retrieval is sufficient.
* Respect applicable platform restrictions.

### 16.6. Availability Verification

Availability verification should be an explicit adapter operation.

The operation must distinguish:

* Confirmed observable availability.
* Confirmed unavailability.
* Unknown availability.
* Failed verification.

A successful HTTP response alone must not establish availability.

Verification results must include observation time and supporting evidence where practical.

## 17. Evidence and Knowledge Architecture

### 17.1. Evidence Provenance

Evidence records should preserve:

* Source reference.
* Retrieval timestamp.
* Relevant content reference.
* Extraction method.
* Source type.
* Applicable reliability information.

Evidence should be linked to claims and assessments.

### 17.2. Product Knowledge Reuse

Product knowledge should be reusable across:

* Search intentions.
* Marketplace sources.
* Listings.
* Discovery workflows.
* Deal assessments.

The system should avoid repeating research when sufficiently recent and relevant knowledge already exists.

### 17.3. Knowledge Freshness

Knowledge freshness policies should depend on the type of information.

Examples:

| Information | Expected Change Rate |
| --- | --- |
| Product dimensions | Low |
| Manufacturing specifications | Low |
| Spare parts availability | Medium |
| Product reputation | Medium |
| Retail price | High |
| Listing availability | Very high |

Freshness policies should not apply a universal expiration period to every kind of knowledge.

### 17.4. Retrieval Strategy

Initial knowledge retrieval should use:

* Relational queries.
* Product identifiers.
* Normalized aliases.
* Structured filters.
* PostgreSQL text search where useful.

Semantic retrieval and vector search may be introduced when evaluated requirements justify them.

A dedicated vector database is not an initial dependency.

## 18. API Architecture

### 18.1. REST API

FastAPI will expose application capabilities through a REST-oriented interface.

Initial resource candidates include:

/api/v1/profile
/api/v1/search-intents
/api/v1/search-intents/{id}
/api/v1/search-intents/{id}/runs
/api/v1/listings
/api/v1/recommendations
/api/v1/feedback
/api/v1/workflow-runs
/api/v1/jobs

The exact API contract will be defined incrementally.

### 18.2. Asynchronous Operations

Long-running operations should return an execution reference.

For example:

POST /api/v1/search-intents/{id}/runs
HTTP/1.1 202 Accepted
Location: /api/v1/workflow-runs/{runId}

Clients should be able to inspect execution progress independently.

### 18.3. Transport Models

HTTP request and response models should remain separate from persistence models.

Transport validation does not replace domain validation.

### 18.4. Error Responses

API errors should use a consistent machine-readable structure.

The API should distinguish:

* Invalid input.
* Missing resources.
* Domain conflicts.
* Unsupported operations.
* Authorization failures.
* Temporary service failures.

Internal implementation details and secrets must not be exposed.

### 18.5. Additional Interfaces

Future interfaces may include:

* Command-line interface.
* Telegram bot.
* MCP server.
* Web dashboard.

These interfaces should reuse application use cases rather than implementing independent business logic.

## 19. Events and Side Effects

### 19.1. Domain Events

Domain events may represent meaningful business occurrences.

Examples:

* ListingDiscovered.
* ListingPriceChanged.
* SearchIntentActivated.
* RecommendationCreated.
* FeedbackRecorded.

The presence of domain events does not require a distributed message broker.

### 19.2. Transactional Side Effects

Operations that require reliable execution after a database transaction may use a transactional outbox or equivalent durable mechanism.

Examples:

* Notification delivery.
* Follow-up research.
* Recommendation reassessment.
* Execution requests triggered by domain changes.

The initial durable job queue may satisfy some of these requirements when jobs are created within the relevant business transaction.

A separate outbox should be introduced only when needed.

### 19.3. External Side Effects

External side effects should use stable operation identities where possible.

The system should distinguish logical notification identity from delivery attempts.

Duplicate external effects may still occur when an external provider does not support idempotency.

Such limitations must be represented in the delivery design.

## 20. Concurrency and Resource Management

### 20.1. Async I/O

Python asynchronous I/O should be used for operations that primarily wait on external systems.

Examples:

* HTTP requests.
* Database operations.
* Model inference requests.
* Browser automation.
* Notification delivery.

CPU-bound operations should not block the application event loop.

### 20.2. Bounded Concurrency

Concurrency limits should be configurable independently for:

* Marketplace requests.
* Browser sessions.
* Local inference.
* Remote inference.
* Workflow execution.
* Notification delivery.

The system must not create unbounded asynchronous tasks.

### 20.3. Backpressure

Workers should claim work according to available execution capacity.

Large search results should be processed in bounded batches.

The system should avoid loading unnecessary historical data into memory.

### 20.4. Local Resource Constraints

Local inference and browser automation may compete for CPU and memory.

Deployment configuration should support conservative concurrency limits appropriate to available hardware.

## 21. Observability

### 21.1. Structured Logging

Logs should use structured fields.

Relevant identifiers may include:

* Correlation ID.
* Workflow run ID.
* Job ID.
* Search intention ID.
* Source ID.
* Listing ID.
* Agent run ID.
* Model provider.

Logs must not contain secrets or unnecessary personal data.

### 21.2. Metrics

Initial operational metrics should include:

| Area | Metrics |
| --- | --- |
| Execution | Job duration, queue depth, retries, failures |
| Scheduling | Scheduling delay, missed runs |
| Marketplaces | Request success, latency, rate limiting |
| Listings | Discovered, normalized, duplicated, verified |
| Agents | Invocation count, latency, validation failures |
| Models | Token usage, estimated cost, provider failures |
| Recommendations | Created, suppressed, delivered |
| Resources | Worker utilization, database connections |

### 21.3. Tracing

OpenTelemetry may provide tracing across:

* API requests.
* Workflow execution.
* Marketplace operations.
* Agent invocations.
* Tool calls.
* Database operations.

Trace correlation should remain available across asynchronous execution boundaries.

### 21.4. Agent Execution Records

Operational traces and persistent agent execution records serve different purposes.

Persistent records should preserve relevant decision context, including:

* Agent identity and version.
* Model identity.
* Prompt version.
* Input references.
* Structured output.
* Evidence references.
* Tool execution metadata.
* Usage information.
* Validation outcome.

The system should not depend on access to hidden model reasoning.

## 22. Security and Privacy

### 22.1. Trust Boundaries

The following inputs must be treated as untrusted:

* Marketplace descriptions.
* Product reviews.
* External webpages.
* User-uploaded content.
* Retrieved documents.
* Model-generated outputs.
* Agent tool responses.

### 22.2. Prompt Injection

External content may contain instructions intended to influence model behavior.

Agents must treat retrieved content as data rather than authoritative instructions.

Security controls should include:

* Restricted tool access.
* Explicit execution policies.
* Input and output validation.
* Domain-level authorization.
* Bounded network capabilities.
* Separation of external content from trusted instructions.

Prompt instructions alone are not a sufficient security boundary.

### 22.3. Network Security

External retrieval should protect against unsafe destination access.

Relevant controls include:

* URL validation.
* Redirect validation.
* Restrictions on internal network destinations.
* Request timeouts.
* Response size limits.
* Approved source policies.

### 22.4. Secret Management

Secrets must not be committed to source control.

Examples include:

* Model provider API keys.
* Database credentials.
* Notification credentials.
* Marketplace credentials.

Initial deployments may use environment variables or mounted secret files.

### 22.5. Data Disclosure

Model integrations must respect data disclosure policies.

Local-only information must not be sent to remote providers without authorization.

Buyer preferences and inventory information should be disclosed only when necessary for the task.

### 22.6. Application Access

The initial system should default to private access.

A publicly exposed deployment requires appropriate authentication, authorization, and transport security.

Single-user operation does not remove the need for security boundaries.

### 22.7. Purchasing Authority

The system must not automatically:

* Purchase products.
* Transfer money.
* Submit payment information.
* Negotiate with sellers.
* Commit the buyer to external transactions.

These operations are outside the initial product scope.

## 23. Testing Strategy

### 23.1. Unit Tests

Unit tests should cover:

* Domain invariants.
* Value objects.
* Lifecycle transitions.
* Constraint resolution.
* Price calculations.
* Deduplication policies.
* Recommendation eligibility.
* Workflow branching.

Unit tests should not require external services.

### 23.2. Integration Tests

Integration tests should cover:

* PostgreSQL persistence.
* Database migrations.
* Transaction behavior.
* Concurrent job claiming.
* Worker lease recovery.
* Application use cases.
* API behavior.
* Durable execution state.

Testcontainers may provide isolated PostgreSQL environments.

### 23.3. Adapter Contract Tests

Marketplace adapters should be tested against representative source fixtures.

Contract tests should cover:

* Listing extraction.
* Price normalization.
* Missing fields.
* Availability states.
* Pagination.
* Unexpected source responses.
* Access restrictions.
* Source-specific errors.

Live marketplace tests should be optional and subject to applicable access restrictions.

### 23.4. Workflow Tests

Workflow tests should verify:

* Successful execution.
* Partial success.
* Retry behavior.
* Cancellation.
* Checkpoint recovery.
* Duplicate execution.
* Failure isolation.
* Budget exhaustion.

### 23.5. Agent Tests

Agent tests should use controlled model responses where deterministic behavior is required.

Tests should validate:

* Input construction.
* Output validation.
* Tool authorization.
* Error handling.
* Execution limits.
* Domain acceptance rules.

### 23.6. Agent Evaluations

Agent quality should be measured using dedicated evaluation datasets.

Candidate evaluation tasks include:

* Search intent extraction.
* Product identification.
* Constraint interpretation.
* Product claim extraction.
* Evidence grounding.
* Relevance classification.
* Deal assessment.
* Discovery usefulness.

Evaluation results should be associated with model, agent, and prompt versions.

Model evaluations are distinct from deterministic unit tests.

### 23.7. End-to-End Tests

End-to-end tests should verify complete user scenarios.

The first scenario should cover:

1. Create a search intention.
2. Request execution.
3. Discover fixture-based listings.
4. Normalize and persist observations.
5. Verify availability.
6. Create eligible recommendations.
7. Retrieve recommendations.
8. Record feedback.

External model providers should not be mandatory for the baseline end-to-end test suite.

## 24. Repository Structure

The following structure represents the intended organization as the project evolves.

```text
grail/
├── .github/
│   ├── workflows/
│   ├── ISSUE_TEMPLATE/
│   └── pull_request_template.md
│
├── docs/
│   ├── PRODUCT_VISION.md
│   ├── DOMAIN_MODEL.md
│   ├── ARCHITECTURE.md
│   ├── ROADMAP.md
│   ├── adr/
│   ├── research/
│   └── diagrams/
│
├── src/
│   └── grail/
│       ├── bootstrap/
│       ├── config/
│       ├── shared/
│       │
│       ├── interfaces/
│       │   ├── http/
│       │   └── cli/
│       │
│       ├── modules/
│       │   ├── buyer/
│       │   ├── searches/
│       │   ├── marketplace/
│       │   ├── products/
│       │   ├── deals/
│       │   ├── discovery/
│       │   ├── recommendations/
│       │   ├── monitoring/
│       │   └── feedback/
│       │
│       ├── execution/
│       │   ├── jobs/
│       │   ├── scheduler/
│       │   ├── workers/
│       │   └── workflows/
│       │
│       ├── intelligence/
│       │   ├── agents/
│       │   ├── models/
│       │   ├── tools/
│       │   └── prompts/
│       │
│       └── integrations/
│           ├── marketplaces/
│           ├── research/
│           ├── models/
│           └── notifications/
│
├── migrations/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── contract/
│   ├── workflow/
│   ├── e2e/
│   └── fixtures/
│
├── evals/
│   ├── datasets/
│   └── scenarios/
│
├── scripts/
├── Dockerfile
├── compose.yaml
├── pyproject.toml
├── uv.lock
├── .env.example
├── README.md
├── AGENTS.md
└── CONTRIBUTING.md
```

Directories should be introduced when they acquire actual responsibilities.

The repository must not be initialized with unnecessary empty architectural scaffolding.

## 25. Development Standards

### 25.1. Python Standards

The project should use:

* Explicit type annotations.
* Clear module boundaries.
* Typed application contracts.
* Small cohesive functions.
* Explicit error handling.
* Context managers for resource lifecycle.
* Immutable value objects where appropriate.
* Standard Python conventions.

Dynamic typing should not be used as a substitute for clear contracts.

### 25.2. Code Quality

Ruff should enforce formatting and linting.

Pyright should enforce static type checking.

Strict typing should be applied to application and domain code, with explicit exceptions for external libraries where necessary.

### 25.3. Dependency Management

Dependencies should be managed through pyproject.toml and locked with uv.

New dependencies should have a demonstrated purpose.

Dependency additions should consider:

* Maintenance.
* Licensing.
* Security.
* Runtime compatibility.
* Operational complexity.

### 25.4. Continuous Integration

The initial CI pipeline should include:

* Dependency installation.
* Formatting validation.
* Linting.
* Static type checking.
* Unit tests.
* Integration tests.
* Migration validation.

Agent evaluations may run in separate workflows because they can require external models and additional execution budgets.

### 25.5. AI-Assisted Development

Coding agents should follow repository-defined engineering instructions.

Agents should:

* Work within the scope of an issue.
* Respect module boundaries.
* Preserve existing behavior unless changes are requested.
* Add appropriate tests.
* Identify architectural implications.
* Avoid introducing unnecessary dependencies.
* Report uncertainty and incomplete validation.
* Produce reviewable changes.

Architecturally significant changes should require an ADR or an update to an existing decision.

## 26. Deployment Architecture

### 26.1. Initial Deployment

Docker Compose is proposed for the initial self-hosted deployment.

Candidate services:

* API.
* Scheduler.
* Worker.
* PostgreSQL.

Local inference may run outside Docker when required by the host’s hardware acceleration or model runtime.

### 26.2. Configuration

Application configuration should be environment-driven and validated during startup.

Configuration categories may include:

* Database.
* Runtime role.
* Source adapters.
* Model providers.
* Execution limits.
* Scheduling.
* Logging.
* Notifications.
* Security.

Invalid required configuration should fail startup explicitly.

### 26.3. Health Checks

The application should expose appropriate health information.

Health checks should distinguish:

* Process liveness.
* Application readiness.
* Database connectivity.
* Worker operational state.

Temporary unavailability of an optional external source should not necessarily make the entire application unready.

### 26.4. Shutdown

Runtime processes should support graceful shutdown.

Workers should stop claiming new work and attempt to reach a safe execution boundary.

Interrupted work should remain recoverable through durable execution state.

### 26.5. Backup and Recovery

PostgreSQL data should be backed up regularly.

Recovery procedures should be documented and tested.

The system should distinguish valuable accumulated business knowledge from replaceable operational artifacts.

## 27. Architecture Evolution

### Phase A — Foundation

Establish:

* Python project.
* Development environment.
* CI.
* Application configuration.
* Database access.
* Testing infrastructure.
* Basic API.

### Phase B — Deterministic Core

Establish:

* Search intentions.
* Source adapter contracts.
* Listing normalization.
* Persistence.
* Availability verification.
* Basic recommendations.

### Phase C — Reliable Execution

Introduce:

* Durable jobs.
* Scheduler.
* Workers.
* Retry policies.
* Execution history.
* Recovery behavior.

### Phase D — Intelligence Foundation

Introduce:

* Model gateway.
* Structured model outputs.
* Agent execution records.
* Initial agent evaluations.
* Intent interpretation.
* Search planning.

### Phase E — Agent Orchestration

Introduce:

* Multi-step intelligent workflows.
* Product identification.
* Evidence collection.
* Product knowledge reuse.
* Bounded agent tools.
* Execution budgets.

### Phase F — Deal Intelligence

Introduce:

* Market valuation.
* Contextual deal assessment.
* Advanced recommendation policies.
* Historical comparisons.

### Phase G — Autonomous Discovery

Introduce:

* Discovery workflows.
* Policy-constrained exploration.
* Candidate promotion.
* Feedback-driven personalization.

### Phase H — External Interfaces

Introduce additional interfaces according to demonstrated user needs.

Potential interfaces include:

* Telegram.
* MCP.
* Web dashboard.

Infrastructure evolution should follow actual operational requirements.

## 28. Architecture Decision Records

The [ADR index](adr/README.md#index) owns decision identifiers and status. The [ADR process](adr/README.md) defines the lifecycle and template. Accepted decisions bind implementation. Proposed and reserved records await review.

The development factory that builds this product is a separate concern from the product
architecture; its governance — authority boundaries, merge policy, and the human-gated
self-improvement meta-loop — is recorded in [ADR-0006](adr/0006-autonomous-development-factory.md)
and [ADR-0010](adr/0010-factory-self-improvement-meta-loop.md), not in this document.

Future decision topics: module boundaries, durable execution, agent framework, evidence/history persistence, agent authority, deployment, and external-content trust boundaries. Assign identifiers when creating records and accept decisions after explicit review.

## 29. Architectural Risks

| Risk | Mitigation |
| --- | --- |
| Marketplace access is unreliable or restricted | Validate source feasibility before extensive implementation |
| Excessive framework coupling | Keep domain and application contracts framework-independent |
| Overengineered workflow infrastructure | Implement only required execution semantics |
| Poor local model quality | Evaluate capabilities before assigning critical responsibilities |
| Unbounded agent execution | Apply explicit budgets and restricted tools |
| Duplicate processing | Use durable identities and idempotent operations |
| Stale recommendations | Apply explicit freshness policies and final verification |
| Unreliable product identification | Preserve uncertainty and evidence |
| Excessive model costs | Filter early, cache knowledge, route models deliberately |
| Weak module boundaries | Enforce public interfaces and dependency rules |
| Local resource exhaustion | Bound concurrency and isolate runtime responsibilities |
| Prompt injection | Restrict tools and validate all external content |
| Accumulating historical data | Introduce measured retention policies |
| Premature architecture complexity | Deliver incremental vertical slices |

## 30. Open Architectural Questions

The following decisions require further investigation:

* Which marketplace provides the most reliable permitted initial data access?
* What additional dependency compatibility constraints arise beyond the current Python 3.13 baseline?
* What capabilities does the available local model runtime expose?
* How reliable are structured outputs from the local model?
* Is PydanticAI the most appropriate initial agent framework?
* What execution durability is required for the first useful workflow?
* When would a dedicated workflow engine become justified?
* How should raw source evidence be retained?
* What concurrency limits are appropriate for the deployment hardware?
* Which availability freshness policies should apply to each source?
* How should model usage and execution cost be measured?
* Which product research sources provide reliable reusable evidence?
* Which authentication strategy is appropriate for initial private deployment?
* What retention policies are required for operational and business data?

These questions should be resolved through focused technical spikes and ADRs.

## 31. Architecture North Star

Grail should be a reliable software system that uses artificial intelligence deliberately.

Its architecture must make intelligence observable, replaceable, testable, and controllable.

The system should remain capable of performing useful deterministic operations when AI components or external providers are unavailable.

Complexity should accumulate only when it produces measurable improvements in reliability, intelligence, or user value.
