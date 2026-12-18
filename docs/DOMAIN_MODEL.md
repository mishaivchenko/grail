# Grail — Domain Model

[Documentation map](README.md) · [Visual overview](diagrams/grail-overview.html)

> Conceptual contracts. The current application has no implemented domain modules.

**Jump to:** [Ubiquitous Language](#4-ubiquitous-language) · [Domain Boundaries](#5-domain-boundaries) · [Search Management](#7-search-management) · [Marketplace Intelligence](#8-marketplace-intelligence) · [Business Invariants](#18-business-invariants) · [Open Domain Questions](#24-open-domain-questions)

| Metadata | Value |
| --- | --- |
| Version | 0.1.0 |
| Status | Draft |
| Last updated | 2026-12-18 |
| Related documents | PRODUCT_VISION.md |

## 1. Purpose

This document defines the conceptual domain model of Grail.

It establishes a shared language, domain boundaries, entity responsibilities, relationships, lifecycle rules, and business invariants.

The domain model is intentionally independent of:

* Programming languages.
* Persistence technologies.
* API frameworks.
* Marketplace implementations.
* Language model providers.
* Agent orchestration frameworks.
* Deployment infrastructure.

The conceptual model does not prescribe a one-to-one mapping between domain concepts, database tables, application modules, or software classes.

## 2. Fundamental Domain Principles

### 2.1. Intent Is Not a Query

A user expresses a desired outcome.

The system determines how to search for that outcome.

A single search intention may generate multiple search strategies and marketplace-specific queries.

### 2.2. A Listing Is Not a Product

A product represents a manufactured or otherwise identifiable item.

A listing represents an individual commercial offer.

Multiple listings may refer to the same product.

Product knowledge must remain available after individual listings disappear.

### 2.3. An Observation Is Not a Permanent Fact

Prices, availability, product condition, and seller-provided information may change over time.

Observations must retain their temporal context and provenance.

### 2.4. An Assessment Is Not a Fact

AI-generated conclusions, market valuations, product identifications, and quality evaluations represent assessments.

Assessments must remain distinguishable from directly observed information.

### 2.5. A Discount Is Not Necessarily a Deal

A purchasing opportunity must be evaluated against relevant market conditions, product quality, condition, ownership costs, and user requirements.

### 2.6. A Deal Is Not Necessarily a Recommendation

A commercially attractive offer may still be irrelevant to a particular user.

Recommendations require contextual evaluation.

### 2.7. Unknown Is a Valid State

Missing, ambiguous, contradictory, or inaccessible information must not be converted into unsupported certainty.

## 3. Domain Overview

```mermaid
flowchart TD
    Profile[Buyer Profile]
    Inventory[Personal Inventory]
    Intent[Search Intent]
    Strategy[Search Strategy]
    Query[Search Query]
    Source[Marketplace Source]
    Listing[Listing]
    Observation[Listing Observation]
    Product[Product]
    Evidence[Evidence]
    Valuation[Market Valuation]
    Assessment[Deal Assessment]
    Recommendation[Recommendation]
    Feedback[Feedback]
    Profile --> Intent
    Profile --> Assessment
    Inventory --> Assessment
    Intent --> Strategy
    Strategy --> Query
    Query --> Source
    Source --> Listing
    Listing --> Observation
    Listing -. Product identification .-> Product
    Evidence --> Product
    Evidence --> Valuation
    Product --> Assessment
    Observation --> Assessment
    Valuation --> Assessment
    Intent --> Assessment
    Assessment --> Recommendation
    Recommendation --> Feedback
    Feedback --> Profile
```

This diagram represents conceptual relationships rather than implementation dependencies.

## 4. Ubiquitous Language

| Term | Definition |
| --- | --- |
| Buyer | The person whose purchasing interests the system serves |
| Buyer Profile | Persistent representation of purchasing preferences |
| Preference | A desirable characteristic that may influence decisions |
| Constraint | A requirement restricting acceptable outcomes |
| Search Intent | A persistent description of a desired purchasing outcome |
| Search Strategy | A versioned plan for discovering relevant offers |
| Search Query | A concrete request against a particular source |
| Source | An external marketplace, retailer, or information provider |
| Product | A reusable identity representing a product model |
| Product Variant | A distinguishable configuration of a product |
| Listing | A specific commercial offer published by a source |
| Observation | Information collected at a particular point in time |
| Evidence | Traceable information supporting a claim or assessment |
| Claim | A statement about a product, listing, or market |
| Identification | An assessment linking a listing to a product |
| Market Valuation | An estimated market value supported by observations |
| Deal | A purchasing opportunity within a defined context |
| Deal Assessment | An evaluation of the attractiveness of an opportunity |
| Recommendation | A decision to present an opportunity to a buyer |
| Watch | A persistent monitoring instruction |
| Discovery | Exploration beyond explicitly requested products |
| Feedback | A recorded user response or preference correction |
| Workflow | A defined process coordinating multiple operations |
| Workflow Run | An individual execution of a workflow |
| Agent Run | An individual execution of an AI agent |

## 5. Domain Boundaries

Grail is organized into the following conceptual domains.

| Domain | Responsibility | Classification |
| --- | --- | --- |
| Buyer Context | Preferences, constraints, ownership information | Supporting |
| Search Management | Purchasing intentions and search strategies | Core |
| Marketplace Intelligence | Listings and market observations | Supporting |
| Product Intelligence | Product identity and reusable knowledge | Core |
| Deal Intelligence | Valuation and opportunity assessment | Core |
| Discovery | Exploration of unfamiliar products and opportunities | Core |
| Recommendations | Selection and presentation of relevant opportunities | Core |
| Monitoring | Watches, schedules, and change detection | Supporting |
| Feedback | User interactions and preference refinement | Supporting |
| Execution Management | Workflow execution and operational state | Generic |

These boundaries are logical. They do not require separate services or deployment units.

## 6. Buyer Context

### 6.1. BuyerProfile

Represents the buyer’s persistent purchasing context.

Responsibilities:

* Maintain explicit preferences.
* Maintain default purchasing constraints.
* Represent category-specific interests.
* Define geographic and delivery preferences.
* Define acceptable product conditions.
* Maintain exclusions.
* Control discovery preferences.

Conceptual attributes:

| Attribute | Description |
| --- | --- |
| BuyerId | Stable buyer identity |
| Preferences | Explicit and inferred preferences |
| DefaultConstraints | Default purchasing requirements |
| Interests | Categories and topics of interest |
| Exclusions | Explicitly unwanted characteristics |
| MarketPreferences | Geographic and source preferences |
| DiscoverySettings | Autonomous discovery boundaries |
| Revision | Version of the profile |

### 6.2. Preference

Represents a characteristic that influences purchasing decisions.

Examples:

* Prefer products manufactured in Japan.
* Prefer durable and repairable products.
* Prefer understated design.
* Prefer premium second-hand products.
* Prefer Gore-Tex footwear.

A preference may have:

* Scope.
* Strength.
* Origin.
* Confidence.
* Supporting feedback.
* Creation and modification timestamps.

Preference origins:

* Explicit user input.
* User-confirmed inference.
* Unconfirmed inference.
* System default.

### 6.3. Constraint

Represents a requirement restricting acceptable results.

Examples:

* Maximum total price of 6,000 UAH.
* Footwear size 42 or 42.5.
* Compatible with Apple TV.
* Delivery to Ukraine.
* Waterproof construction required.

Constraints may be mandatory or flexible.

Mandatory constraints cannot be silently relaxed by an agent.

Flexible constraints may be relaxed only when the resulting deviation is explicitly represented.

### 6.4. Preference Resolution

Conflicting preferences and constraints should be resolved using the following precedence:

1. Explicit constraints of the current search intention.
2. Explicit preferences of the current search intention.
3. Explicit category-specific buyer preferences.
4. Explicit global buyer preferences.
5. User-confirmed inferred preferences.
6. Unconfirmed inferred preferences.
7. System defaults.

Higher-priority preferences do not override mandatory constraints.

Conflicts between mandatory constraints must be surfaced rather than resolved through unsupported assumptions.

### 6.5. OwnedItem

Represents a product or item already owned by the buyer.

Conceptual attributes:

* OwnedItemId.
* BuyerId.
* ProductId, when identified.
* ProductVariantId, when applicable.
* User-provided description.
* Condition.
* Acquisition information.
* Ownership status.
* Compatibility information.

Ownership states:

* Owned.
* Planned for replacement.
* Listed for sale.
* Sold.
* Disposed.
* Unknown.

Owned items may exist without an identified canonical product.

## 7. Search Management

### 7.1. SearchIntent

Represents a persistent purchasing objective.

Examples:

Find a lightweight premium down jacket suitable as a replacement for an existing Rab Zero G.

Find an Apple TV at or below a specified budget.

Discover durable waterproof winter footwear from premium manufacturers.

Conceptual attributes:

| Attribute | Description |
| --- | --- |
| SearchIntentId | Stable identity |
| BuyerId | Owner of the intention |
| OriginalDescription | Original user request |
| Objective | Structured purchasing objective |
| IntentType | Nature of the search |
| Constraints | Mandatory and flexible requirements |
| Preferences | Search-specific preferences |
| Priority | Relative importance |
| Status | Lifecycle state |
| Revision | Version of the intention |
| CreatedAt | Creation time |
| UpdatedAt | Last modification time |

Supported intent types:

* Specific product.
* Requirement-based.
* Replacement.
* Upgrade.
* Alternative exploration.
* Category discovery.

The intent type describes the purchasing objective rather than the execution mechanism.

### 7.2. SearchIntent Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Active
    Draft --> Cancelled
    Active --> Paused
    Paused --> Active
    Active --> Completed
    Paused --> Completed
    Active --> Cancelled
    Paused --> Cancelled
    Completed --> [*]
    Cancelled --> [*]
```

Definitions:

| State | Meaning |
| --- | --- |
| Draft | The intention is not ready for execution |
| Active | The intention is eligible for scheduled or manual execution |
| Paused | Automatic execution is suspended |
| Completed | The purchasing objective has been fulfilled or closed |
| Cancelled | The objective is no longer relevant |

An active intention may experience failed executions without changing its lifecycle state.

Execution failures belong to execution management.

### 7.3. SearchStrategy

Represents a plan for discovering offers satisfying a search intention.

A strategy may contain:

* Candidate products.
* Candidate manufacturers.
* Alternative product names.
* Search terms.
* Source selection.
* Query expansion rules.
* Filtering requirements.
* Search coverage objectives.

Strategies may be generated manually, deterministically, or by AI agents.

A strategy must reference the revision of the search intention from which it was derived.

Strategies are versioned to support traceability and reproducibility.

### 7.4. SearchQuery

Represents a concrete search operation against a specific source.

Examples:

* OLX search for Rab Zero G L.
* Shafa search for Montbell пуховик.
* Retailer search for a manufacturer model number.

Conceptual attributes:

* SearchQueryId.
* SearchStrategyId.
* SourceId.
* Search expression.
* Source-specific filters.
* Expected product category.
* Execution eligibility.

Source-specific query representations must not become part of the canonical search intention.

### 7.5. SearchResult

Represents a relationship between a search execution and a discovered listing.

A listing may be discovered by:

* Multiple search queries.
* Multiple search intentions.
* Multiple discovery workflows.
* Multiple executions of the same query.

Search results must preserve these relationships without duplicating the listing itself.

## 8. Marketplace Intelligence

### 8.1. Source

Represents an external provider of marketplace or retail information.

Examples:

* OLX.
* Shafa.
* A manufacturer outlet.
* A specialized retailer.

Conceptual attributes:

* SourceId.
* Name.
* Source type.
* Geographic coverage.
* Supported capabilities.
* Operational status.

Potential capabilities:

* Search.
* Listing retrieval.
* Availability verification.
* Price retrieval.
* Product metadata retrieval.

Not every source supports every capability.

Technical access configuration and credentials are not part of the marketplace domain model.

### 8.2. Listing

Represents a distinct commercial offer.

Conceptual attributes:

| Attribute | Description |
| --- | --- |
| ListingId | Internal stable identity |
| SourceId | Originating source |
| ExternalListingId | Source-provided identifier, when available |
| CanonicalUrl | Preferred direct listing URL |
| FirstSeenAt | First discovery time |
| LastSeenAt | Most recent discovery time |
| LatestObservation | Latest accepted observation reference |
| Identification | Current product identification reference |

A listing is independent of the search intention that discovered it.

Listing identity should be established using reliable source-specific identifiers where available.

URL normalization may be used as a fallback when stable external identifiers are unavailable.

### 8.3. ListingObservation

Represents an immutable observation of a listing at a particular point in time.

Conceptual attributes:

* ListingObservationId.
* ListingId.
* ObservedAt.
* Title.
* Description.
* Asking price.
* Currency.
* Seller-reported condition.
* Available images or image references.
* Delivery information.
* Seller-provided attributes.
* Observed availability.
* Evidence references.

Observations preserve historical information.

The latest listing state may be represented as a projection derived from accepted observations.

Historical observations must not be overwritten when prices or descriptions change.

### 8.4. AvailabilityObservation

Represents the result of an availability check.

Availability states:

| State | Meaning |
| --- | --- |
| Available | The source currently presents the offer as available |
| Reserved | The source indicates temporary reservation |
| Sold | The source explicitly indicates the item has been sold |
| Removed | The listing has been explicitly removed |
| Unavailable | The offer is confirmed unavailable without a more specific reason |
| Unknown | Availability cannot be reliably established |

Availability observations include:

* Observation time.
* Verification method.
* Observed status.
* Supporting evidence.
* Verification outcome.

Verification outcomes are separate from availability states.

Examples:

* Successful observation.
* Network failure.
* Access denied.
* Rate limited.
* CAPTCHA encountered.
* Unexpected source response.

A failed verification attempt must not be interpreted as a confirmed removal or confirmed availability.

### 8.5. Availability Freshness

Availability is time-sensitive.

An available listing may become stale without an explicit change in its last observed status.

The system must distinguish:

* Last known availability.
* Last successful verification time.
* Latest verification attempt.
* Whether the observation satisfies the current freshness policy.

Freshness is derived from observation age and applicable policy.

It is not a permanent listing state.

### 8.6. Listing Relationships

Multiple listings may represent the same physical item or equivalent commercial offer.

Potential relationships include:

* Duplicate.
* Relisted offer.
* Cross-posted offer.
* Similar offer.
* Unrelated offer.

These relationships may be uncertain.

The system must not automatically merge listings solely because they have similar titles, prices, or photographs.

## 9. Product Intelligence

### 9.1. Product

Represents a reusable canonical product identity.

Examples:

* Rab Zero G Jacket.
* Apple TV 4K, third generation.
* Fellow Opus.
* Oakley Kitchen Sink.

Conceptual attributes:

* ProductId.
* Manufacturer.
* Model name.
* Product category.
* Product generation.
* Known aliases.
* Model identifiers.
* Product claims.
* Knowledge revision.

Products may be created before a matching marketplace listing is discovered.

### 9.2. ProductVariant

Represents a distinguishable configuration of a product.

Examples:

* Jacket size L.
* Footwear size EU 42.
* Device storage capacity of 256 GB.
* Regional hardware configuration.
* Product color.
* Different material configuration.

Variants should be represented when differences materially affect:

* Compatibility.
* Product identification.
* Market valuation.
* User requirements.
* Purchasing decisions.

Variant attributes may differ by category.

The domain must not require every product to share a universal set of technical attributes.

### 9.3. ProductIdentification

Represents an assessment linking a listing to a product or product variant.

Conceptual attributes:

* IdentificationId.
* ListingId.
* CandidateProductId.
* CandidateVariantId.
* Identification status.
* Confidence.
* Supporting evidence.
* Assessment method.
* CreatedAt.

Identification states:

* Unidentified.
* Candidate identified.
* Confirmed.
* Ambiguous.
* Rejected.

Confirmation requires an applicable evidence policy.

A high model-generated confidence score alone is not sufficient evidence of correctness.

A listing may have multiple identification candidates.

### 9.4. ProductClaim

Represents a statement about a product.

Examples:

* The jacket uses 1000-fill-power down.
* The device supports Dolby Atmos.
* The footwear uses a specific outsole compound.
* Replacement batteries are available.
* The product was manufactured in Italy.

Claims may be:

* Supported.
* Disputed.
* Unverified.
* Superseded.

Claims may originate from manufacturers, retailers, independent reviews, user observations, or AI-assisted research.

Conflicting claims must remain distinguishable until resolved.

### 9.5. Evidence

Represents traceable information supporting or contradicting a claim, observation, or assessment.

Conceptual attributes:

| Attribute | Description |
| --- | --- |
| EvidenceId | Stable identity |
| SourceReference | Origin of the information |
| RetrievedAt | Retrieval time |
| PublishedAt | Publication time, when known |
| ContentReference | Reference to relevant source content |
| EvidenceType | Nature of the information |
| Provenance | How the information was obtained |
| Reliability | Contextual reliability assessment |

Evidence types may include:

* Manufacturer documentation.
* Marketplace observation.
* Independent review.
* Retailer specification.
* User-provided information.
* Product photograph.
* Historical price observation.

AI-generated text is not independent evidence.

An AI agent may interpret evidence but must not replace its provenance.

## 10. Deal Intelligence

### 10.1. MarketValuation

Represents an estimated market value for a product or variant within a defined market context.

Conceptual attributes:

* MarketValuationId.
* ProductId.
* ProductVariantId.
* Market context.
* Product condition context.
* Currency.
* Estimated value range.
* Comparable observations.
* Valuation method.
* Confidence.
* CalculatedAt.

Market valuations are time-sensitive.

A valuation based on asking prices must not be represented as a valuation based on completed transactions.

The absence of sufficient comparable data must be represented explicitly.

### 10.2. Deal

Represents a candidate purchasing opportunity.

A deal connects a commercial offer to a purchasing context.

A deal may refer to:

* An individual listing.
* A compatible group of listings.
* A product bundle.

The initial implementation will focus on individual listings.

Bundle opportunities are a future extension.

### 10.3. DealAssessment

Represents an evaluation of a purchasing opportunity.

Conceptual attributes:

| Attribute | Description |
| --- | --- |
| DealAssessmentId | Stable identity |
| DealId | Evaluated opportunity |
| BuyerId | Relevant buyer |
| SearchIntentId | Relevant purchasing intention, if applicable |
| ListingObservationId | Listing state used for evaluation |
| MarketValuationId | Relevant valuation, if available |
| BuyerProfileRevision | Buyer context used for evaluation |
| AssessmentPolicyVersion | Version of evaluation rules |
| Dimensions | Individual evaluation results |
| OverallScore | Optional aggregate score |
| Confidence | Assessment confidence |
| Explanation | Human-readable reasoning |
| EvidenceReferences | Supporting evidence |
| AssessedAt | Evaluation time |

Potential evaluation dimensions:

* Price attractiveness.
* Product quality.
* Durability.
* Product condition.
* Preference alignment.
* Constraint satisfaction.
* Practical usefulness.
* Compatibility.
* Repairability.
* Ownership cost.
* Listing credibility.

Evaluation dimensions may vary by product category.

A universal fixed scoring formula is not a domain requirement.

### 10.4. Constraint Evaluation

Each mandatory constraint should produce an explicit evaluation result:

* Satisfied.
* Violated.
* Unknown.
* Not applicable.

An opportunity with a violated mandatory constraint cannot be presented as fully matching the search intention.

An opportunity with an unknown mandatory constraint may be presented for investigation, but not as a confirmed match.

### 10.5. Assessment Validity

A deal assessment describes an opportunity using a particular set of inputs.

Material changes may invalidate its applicability.

Examples:

* Listing price changes.
* Product identification changes.
* Availability changes.
* Buyer requirements change.
* New evidence contradicts an existing claim.
* Market valuation becomes outdated.

Historical assessments remain useful for traceability.

Reassessment creates a new assessment rather than rewriting the previous decision.

## 11. Discovery

### 11.1. DiscoveryIntent

Represents a persistent exploration objective.

Examples:

* Discover lesser-known premium outdoor manufacturers.
* Explore practical Japanese EDC equipment.
* Identify undervalued previous-generation audio products.

A discovery intention is a specialized search intention with broader exploration boundaries.

It may define:

* Categories.
* Interests.
* Exclusions.
* Budget boundaries.
* Exploration frequency.
* Novelty preferences.
* Autonomy limits.

### 11.2. DiscoveryCandidate

Represents a potentially interesting discovery.

A candidate may refer to:

* A manufacturer.
* A product.
* A product category.
* A material or technology.
* A market opportunity.

Discovery candidates do not necessarily have associated listings.

### 11.3. Discovery Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Accepted
    Proposed --> Rejected
    Proposed --> Expired
    Accepted --> Promoted
    Accepted --> Expired
    Promoted --> [*]
    Rejected --> [*]
    Expired --> [*]
```

Promotion may result in:

* A new search intention.
* A new search strategy.
* Product knowledge research.
* A monitoring instruction.

Promotion must respect the buyer’s autonomy settings.

Discovery must not create unbounded search expansion.

## 12. Recommendations

### 12.1. Recommendation

Represents a decision to present an opportunity to a buyer.

Conceptual attributes:

* RecommendationId.
* BuyerId.
* DealAssessmentId.
* SearchIntentId, when applicable.
* Recommendation reason.
* Priority.
* Creation time.
* Expiration policy.
* Presentation status.

A recommendation is distinct from its delivery through a particular interface.

### 12.2. Recommendation Eligibility

A recommendation should satisfy the applicable recommendation policy.

Potential requirements include:

* Sufficient relevance.
* Acceptable constraint evaluation.
* Sufficient assessment confidence.
* Appropriate availability freshness.
* Meaningful value.
* Absence of unnecessary duplication.
* Compliance with buyer notification preferences.

Recommendations that fail availability requirements may remain accessible as research results but must not be presented as confirmed actionable opportunities.

### 12.3. Recommendation Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Candidate
    Candidate --> Eligible
    Candidate --> Suppressed
    Eligible --> Presented
    Eligible --> Expired
    Presented --> Expired
    Presented --> Superseded
    Suppressed --> [*]
    Expired --> [*]
    Superseded --> [*]
```

User reactions are recorded separately as feedback.

A recommendation may receive multiple interactions without requiring a lifecycle transition for every interaction.

### 12.4. Recommendation Deduplication

The same unchanged opportunity should not repeatedly generate notifications.

A previously presented opportunity may become eligible again following a meaningful change.

Examples:

* Significant price reduction.
* Restored availability.
* Improved product identification.
* New evidence materially changing the assessment.
* Updated buyer requirements.

Deduplication must consider both listing identity and recommendation context.

## 13. Monitoring

### 13.1. Watch

Represents a persistent monitoring instruction.

A watch may target:

* A search intention.
* A listing.
* A product.
* A product variant.
* A discovery objective.

Potential watch conditions:

* New matching listing.
* Price below a threshold.
* Meaningful price reduction.
* Availability change.
* New product alternative.

Watch lifecycle:

* Active.
* Paused.
* Completed.
* Cancelled.

### 13.2. Schedule

Represents the execution timing policy associated with a monitoring instruction.

A schedule may define:

* Execution frequency.
* Time zone.
* Permitted execution windows.
* Next eligible execution time.

Scheduling implementation details are outside the domain model.

### 13.3. Notification

Represents a message intended for delivery to the buyer.

A notification may originate from:

* A recommendation.
* A watch condition.
* A meaningful market change.
* An operational event requiring user attention.

Notification delivery states:

* Pending.
* Delivered.
* Failed.
* Suppressed.

Delivery attempts are separate from the logical notification.

Retrying a delivery must not create a new purchasing opportunity.

## 14. Feedback

### 14.1. Feedback

Represents a recorded user response.

Examples:

* Interesting.
* Not interesting.
* Too expensive.
* Wrong style.
* Incorrect size.
* Already owned.
* Poor condition.
* Incorrect product identification.
* Purchased.
* Find similar products.

Feedback may target:

* A recommendation.
* A product.
* A listing.
* A discovery candidate.
* A product claim.
* A preference.

Conceptual attributes:

* FeedbackId.
* BuyerId.
* Target reference.
* Feedback type.
* Optional explanation.
* CreatedAt.

### 14.2. PreferenceInference

Represents a proposed preference derived from user feedback or interactions.

Conceptual attributes:

* PreferenceInferenceId.
* BuyerId.
* Proposed preference.
* Supporting feedback.
* Confidence.
* Inference method.
* CreatedAt.
* Review status.

Review states:

* Proposed.
* Confirmed.
* Rejected.
* Superseded.

Inferred preferences must not silently override explicit user requirements.

An isolated negative interaction must not automatically become a permanent exclusion.

## 15. Execution Management

Execution management provides traceability and operational control.

It is separate from purchasing objectives and commercial entities.

### 15.1. WorkflowDefinition

Represents a versioned definition of a coordinated process.

Examples:

* Execute a search intention.
* Research a product.
* Evaluate a purchasing opportunity.
* Verify listing availability.
* Perform autonomous discovery.

Workflow definitions describe process identity and version.

Their technical implementation belongs to the architecture.

### 15.2. WorkflowRun

Represents an individual workflow execution.

Conceptual attributes:

* WorkflowRunId.
* WorkflowDefinition reference.
* Workflow version.
* Trigger.
* Input references.
* CorrelationId.
* Status.
* StartedAt.
* CompletedAt.
* Output references.
* Failure information.

Execution states:

* Pending.
* Running.
* Waiting.
* Succeeded.
* Partially succeeded.
* Failed.
* Cancelled.

Partial success is meaningful when independent operations can complete despite failures elsewhere.

### 15.3. SearchRun

Represents an execution of a search strategy or search intention.

A search run may record:

* Search intention revision.
* Strategy version.
* Executed queries.
* Discovered listings.
* Source-specific outcomes.
* Execution duration.
* Failure information.

A search run may be associated with a broader workflow run.

### 15.4. AgentRun

Represents an individual execution of an AI agent.

Conceptual attributes:

* AgentRunId.
* Agent identity.
* Agent version.
* WorkflowRunId, when applicable.
* Input references.
* Model identity.
* Prompt version.
* Tool execution references.
* Structured output reference.
* Execution status.
* Usage information.
* Timing information.

Agent outputs are not automatically authoritative domain facts.

They must pass applicable validation and domain acceptance rules.

### 15.5. Execution Attempts

A logical operation may require multiple execution attempts.

Attempts may differ in:

* Execution time.
* Failure reason.
* Model selection.
* Source response.
* Retry outcome.

Logical operations and execution attempts must remain distinguishable.

Retries must not create duplicate business effects.

## 16. Aggregate Boundaries

The following aggregate boundaries are initial design candidates.

| Aggregate Root | Owned Concepts |
| --- | --- |
| BuyerProfile | Preferences and default constraints |
| OwnedItem | Ownership-specific attributes |
| SearchIntent | Objective, constraints, preferences and lifecycle |
| SearchStrategy | Versioned strategy and associated queries |
| Listing | Listing identity and current references |
| Product | Canonical identity and aliases |
| ProductVariant | Variant identity and category-specific attributes |
| Deal | Opportunity identity |
| Recommendation | Presentation eligibility and lifecycle |
| Watch | Monitoring target and conditions |
| DiscoveryCandidate | Discovery proposal and lifecycle |
| WorkflowRun | Logical execution state |

High-volume historical records should not require loading an entire aggregate.

Examples:

* Listing observations.
* Agent runs.
* Execution attempts.
* Evidence records.
* Deal assessments.
* User feedback.

Aggregate boundaries must be validated against actual consistency requirements during implementation.

A conceptual relationship does not imply that one aggregate owns another.

## 17. Value Objects

Candidate value objects include:

| Value Object | Responsibility |
| --- | --- |
| Money | Amount and currency |
| MoneyRange | Lower and upper monetary bounds |
| PriceBreakdown | Known purchasing cost components |
| ProductIdentifier | Manufacturer or model identifier |
| ExternalIdentifier | Source-specific identity |
| ListingUrl | Direct listing reference |
| ProductCondition | Normalized condition classification |
| Confidence | Bounded confidence representation |
| EvidenceReference | Reference to supporting evidence |
| ConstraintEvaluation | Result of evaluating a requirement |
| MarketContext | Geographic and commercial valuation context |
| TimeRange | Bounded temporal interval |
| SearchPriority | Relative search importance |

Value objects should represent domain semantics rather than merely wrap primitive values without adding meaning.

### 17.1. Money

Monetary values must include a currency.

Monetary comparisons across currencies require an explicit conversion context.

Financial calculations must avoid binary floating-point representations where precision matters.

### 17.2. PriceBreakdown

A purchasing cost may include:

* Asking price.
* Delivery.
* Import charges.
* Marketplace fees.
* Required accessories.
* Known repair costs.

Unknown cost components must not be silently represented as zero.

The system must distinguish a known total cost from an incomplete cost estimate.

### 17.3. Confidence

Confidence represents uncertainty associated with an assessment.

Confidence values must not be treated as calibrated probabilities unless calibration has been established.

The meaning of confidence may depend on the assessment method and evaluation policy.

## 18. Business Invariants

The following invariants apply across the domain.

| ID | Invariant |
| --- | --- |
| INV-001 | A listing belongs to exactly one originating source |
| INV-002 | A listing may be associated with multiple search intentions |
| INV-003 | Product identity is independent of listing availability |
| INV-004 | Historical observations must not be silently overwritten |
| INV-005 | Every monetary value must include a currency |
| INV-006 | Failed verification does not establish availability |
| INV-007 | Stale availability must not be presented as recently verified |
| INV-008 | Mandatory constraints must not be silently relaxed |
| INV-009 | Unknown constraint satisfaction must not be represented as confirmed satisfaction |
| INV-010 | Explicit preferences take precedence over inferred preferences |
| INV-011 | AI-generated conclusions must remain distinguishable from source observations |
| INV-012 | Historical assessments must preserve their evaluation context |
| INV-013 | A recommendation must reference the opportunity it represents |
| INV-014 | Repeated execution must not create unintended duplicate business effects |
| INV-015 | A completed or cancelled search intention is not eligible for automatic execution |
| INV-016 | A paused search intention is not eligible for scheduled execution |
| INV-017 | Unsupported information must remain unknown |
| INV-018 | A discovery candidate must not bypass autonomy restrictions |
| INV-019 | Unknown purchasing costs must not be treated as zero |
| INV-020 | User feedback must not be silently converted into an explicit requirement |
| INV-021 | Asking prices must remain distinguishable from completed transaction prices |
| INV-022 | Similar listings must not be merged without sufficient identity evidence |
| INV-023 | Recommendation delivery must not imply a guarantee of product availability |
| INV-024 | A failed search execution must not automatically cancel its search intention |

## 19. Domain Events

Candidate domain events include:

### Buyer Context

* BuyerProfileUpdated.
* PreferenceConfirmed.
* PreferenceRejected.
* OwnedItemRegistered.
* OwnedItemStatusChanged.

### Search Management

* SearchIntentCreated.
* SearchIntentActivated.
* SearchIntentUpdated.
* SearchIntentPaused.
* SearchIntentCompleted.
* SearchIntentCancelled.
* SearchStrategyGenerated.

### Marketplace Intelligence

* ListingDiscovered.
* ListingObservationRecorded.
* ListingPriceChanged.
* ListingAvailabilityChanged.
* ListingVerificationFailed.

### Product Intelligence

* ProductIdentified.
* ProductIdentificationRevised.
* ProductClaimRecorded.
* ProductClaimDisputed.
* ProductKnowledgeUpdated.

### Deal Intelligence

* MarketValuationCalculated.
* DealAssessed.
* DealAssessmentSuperseded.

### Discovery

* DiscoveryCandidateProposed.
* DiscoveryCandidateAccepted.
* DiscoveryCandidateRejected.
* DiscoveryCandidatePromoted.

### Recommendations and Feedback

* RecommendationCreated.
* RecommendationPresented.
* RecommendationExpired.
* FeedbackRecorded.
* PreferenceInferenceProposed.

### Monitoring

* WatchActivated.
* WatchConditionSatisfied.
* NotificationRequested.
* NotificationDelivered.
* NotificationDeliveryFailed.

Domain events describe meaningful business occurrences.

They do not imply the use of event sourcing, a message broker, or distributed infrastructure.

## 20. Temporal Semantics

Grail must distinguish different kinds of time.

| Timestamp | Meaning |
| --- | --- |
| CreatedAt | When an internal record was created |
| PublishedAt | When external information was published |
| ObservedAt | When information was observed |
| RetrievedAt | When source content was retrieved |
| AssessedAt | When an assessment was produced |
| VerifiedAt | When a successful verification occurred |
| RecordedAt | When an observation was persisted |
| PresentedAt | When a recommendation was presented |

These timestamps are not interchangeable.

Delayed ingestion, repeated verification, and asynchronous execution may cause them to differ.

Temporal context is particularly important for:

* Availability.
* Price history.
* Market valuation.
* Recommendation freshness.
* Evidence validity.
* Workflow reproducibility.

## 21. Identity and Versioning

Stable identities should be used for long-lived domain entities.

Versioning should be used when a changing definition affects subsequent decisions.

Versioned concepts include:

* Buyer profiles.
* Search intentions.
* Search strategies.
* Product knowledge.
* Assessment policies.
* Workflow definitions.
* Agent definitions.
* Prompts.

Execution records should reference the relevant versions used during execution.

Reproducibility means preserving the decision context. It does not guarantee that a language model will produce identical output when executed again.

## 22. MVP Domain Scope

The initial implementation should introduce only the concepts required for a complete purchasing workflow.

### Required Concepts

* BuyerProfile.
* Preference.
* Constraint.
* SearchIntent.
* SearchStrategy.
* SearchQuery.
* Source.
* Listing.
* ListingObservation.
* AvailabilityObservation.
* SearchRun.
* DealAssessment.
* Recommendation.
* Watch.
* Feedback.

Product identification may initially be represented using structured candidate information without requiring a complete canonical product catalog.

### Incremental Extensions

The following concepts may be introduced when justified by working functionality:

* ProductVariant.
* ProductClaim.
* Advanced evidence management.
* MarketValuation.
* OwnedItem.
* DiscoveryCandidate.
* PreferenceInference.
* Multi-listing deals.
* Advanced workflow execution management.
* Agent execution analytics.

The conceptual domain model must not become a requirement to implement every entity before delivering the first useful feature.

## 23. Example End-to-End Scenario

A buyer wants to replace an existing lightweight down jacket. The flow below runs an intent through the domain into a recommendation and feedback.

```mermaid
sequenceDiagram
    actor B as Buyer
    participant G as Grail
    B->>G: Intent — premium light down jacket, size L, replace Rab Zero G
    G->>G: Strategy — candidates, alternative makers, multilingual queries
    G->>G: Discovery — many queries resolve to one listing identity
    G->>G: Observation — price, description, size, condition, availability
    G->>G: Identification — proposes a product (exact model uncertain)
    G->>G: Assessment — size, preferences, market comparison, costs, confidence
    G->>G: Verification — availability confirmed (model still uncertain)
    G-->>B: Recommendation — attractive, uncertainty shown explicitly
    B->>G: Feedback — rejects on design
    G->>G: May propose a design preference
```

Two rules the scenario preserves:

* Uncertainty is carried, not hidden — the product stays uncertain through the recommendation.
* Feedback does not silently become a requirement — a design preference may be proposed, but existing mandatory requirements stay unchanged.

## 24. Open Domain Questions

The following questions require further validation:

* What evidence is sufficient to confirm product identification?
* How should category-specific product attributes be represented?
* How should cross-market listing duplicates be identified?
* What constitutes a meaningful price change?
* How should assessment confidence be evaluated and calibrated?
* How should market valuation work when completed transaction data is unavailable?
* Which preference inferences require explicit confirmation?
* How should recommendation suppression behave across overlapping search intentions?
* How should conflicting product claims be resolved?
* What constitutes a materially different product variant?
* How should listing freshness policies vary between sources?
* Which execution concepts require durable persistence from the first release?
* How should purchasing opportunities involving multiple listings be represented?
* Which historical observations should be retained, aggregated, or expired?

These questions should be resolved through implementation experience, source research, and architectural decision records.

## 25. Domain North Star

Grail transforms purchasing intentions and imperfect market observations into evidence-supported, personalized purchasing recommendations.

Its domain model must preserve the distinction between what the user wants, what the market offers, what the system observes, what intelligence components infer, and what the system ultimately recommends.

