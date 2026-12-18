# Grail — Product Vision

[Documentation map](README.md) · [Visual overview](diagrams/grail-overview.html)

> Target product. The first delivery target is the [deterministic monitor](ROADMAP.md#33-initial-execution-plan); the full MVP is broader.

**Jump to:** [Product Vision](#3-product-vision) · [Product Principles](#6-product-principles) · [Core Capabilities](#7-core-capabilities) · [Minimum Viable Product](#11-minimum-viable-product) · [Non-Goals](#12-non-goals) · [Open Product Questions](#16-open-product-questions)

| Metadata | Value |
| --- | --- |
| Version | 0.1.0 |
| Status | Draft |
| Last updated | 2026-12-18 |
| Product name | Grail (working title) |

## 1. Executive Summary

Grail is a personal, AI-powered product discovery and deal intelligence platform designed to help users discover, evaluate, and acquire high-quality products at exceptional value.

Unlike traditional marketplace aggregators and price trackers, Grail combines continuous market monitoring, product research, personalized recommendations, and intelligent discovery.

Grail does not simply search for products. It develops an understanding of what makes a product valuable to a particular user.

Its ultimate purpose is to reduce the time, effort, and uncertainty involved in finding exceptional products while enabling more informed purchasing decisions.

Grail at a glance:

```mermaid
flowchart LR
    Owner([Owner]) -->|describes intent once| Intent[Persistent Search Intent]
    Intent --> Monitor{{Continuous Monitoring}}
    Monitor -->|on a schedule| Sources[(Marketplaces<br/>OLX, Shafa, retailers)]
    Sources --> Pipeline[Deterministic pipeline<br/>normalize, dedupe, verify availability]
    Pipeline --> AI[Bounded AI<br/>identify, value, assess the deal]
    AI --> Reco[A few high-quality recommendations]
    Reco -->|only new or better| Owner
    Owner -->|feedback| Intent
```

## 2. Problem Statement

Online marketplaces and retail platforms contain a vast number of potentially valuable products. However, discovering them requires significant manual effort.

Users face several recurring problems:

* Fragmented marketplaces and retail platforms.
* Inconsistent product descriptions and naming conventions.
* Outdated, unavailable, or misleading listings.
* Limited search capabilities.
* Repetitive manual searches.
* Lack of reliable product quality assessments.
* Difficulty determining fair market value.
* Poor discovery of unfamiliar brands and products.
* Recommendations driven by advertising rather than individual preferences.
* Limited awareness of historical prices and market trends.

Traditional search tools require users to know what they are looking for.

Traditional recommendation systems primarily optimize for engagement, conversion, or commercial objectives.

Neither approach adequately serves users who value product quality, durability, practicality, engineering, and long-term ownership.

## 3. Product Vision

Grail aims to become a persistent personal product intelligence system that understands the user’s preferences, continuously observes relevant markets, and identifies opportunities worth their attention.

The system should be capable of answering three fundamental questions:

1. Where can I find the product I want at the best reasonable price?
2. Is there a better alternative that I have not considered?
3. What exceptional products exist that I do not yet know about?

Grail should evolve from a reactive search assistant into a proactive, evidence-driven discovery system.

Its objective is not to maximize purchases, but to maximize the quality of purchasing decisions.

## 4. Target Audience

### 4.1. Initial User

The initial product is designed for an individual enthusiast who:

* Values quality over quantity.
* Prefers durable and repairable products.
* Appreciates thoughtful engineering and functional design.
* Is comfortable purchasing second-hand products.
* Recognizes the value of previous-generation premium products.
* Enjoys discovering lesser-known manufacturers and specialized equipment.
* Is willing to wait for exceptional purchasing opportunities.
* Wants to minimize repetitive marketplace research.

### 4.2. Potential Future Audience

Grail may eventually serve:

* Buy It For Life enthusiasts.
* Technology enthusiasts.
* Outdoor and sports equipment enthusiasts.
* Audiophiles.
* EDC enthusiasts.
* Second-hand shoppers.
* Collectors of practical and functional products.
* Consumers seeking premium products at reasonable prices.

The initial implementation will prioritize individual use rather than commercial scale.

## 5. Core Value Proposition

Grail provides a continuously operating, personalized intelligence layer across fragmented product markets.

Its primary differentiators are:

### Persistent Search

Users describe their purchasing intentions once. Grail continuously searches for relevant opportunities until those intentions are fulfilled, paused, or cancelled.

### Personalized Discovery

Grail discovers products beyond the user’s existing knowledge by understanding their interests, preferences, and ownership philosophy.

### Product Intelligence

Grail evaluates products based on available evidence, including specifications, materials, construction, durability, reputation, repairability, and practical usefulness.

### Deal Intelligence

Grail distinguishes genuinely attractive purchasing opportunities from ordinary discounts, inflated original prices, and misleading offers.

### Verified Availability

Grail verifies the observable availability of listings before presenting them as actionable opportunities.

### Attention Efficiency

Grail prioritizes a small number of meaningful recommendations over large volumes of unfiltered search results.

## 6. Product Principles

### 6.1. Quality Over Quantity

The system should prioritize exceptional recommendations rather than maximize the number of results.

### 6.2. Value Over Price

The cheapest product is not necessarily the best purchase.

Product quality, condition, expected lifespan, ownership costs, and practical usefulness must be considered alongside price.

### 6.3. Evidence Over Speculation

Product assessments and recommendations should be supported by identifiable evidence.

Missing information and uncertainty must be communicated explicitly.

### 6.4. Freshness Over Coverage

A smaller collection of recently verified listings is preferable to a larger collection of outdated or inaccessible results.

### 6.5. Practicality Over Novelty

Rarity, exclusivity, and novelty are secondary to practical usefulness.

An unusual product should not be recommended solely because it is unusual.

### 6.6. User Interests Over Commercial Interests

Recommendations should optimize for the user’s interests rather than advertising revenue, marketplace conversion, or seller incentives.

### 6.7. User Control Over Autonomy

Users must retain control over search priorities, budgets, preferences, schedules, and autonomous discovery.

### 6.8. Responsible Consumption

Grail should help users avoid unnecessary purchases, redundant products, and misleading bargains.

Choosing not to purchase a product is a valid and potentially optimal outcome.

### 6.9. Privacy and Ownership

Users should retain control over their personal preferences, search history, inventory, and feedback.

The product should support self-hosted operation without requiring unnecessary disclosure of personal data.

## 7. Core Capabilities

### 7.1. Buyer Profile

Grail maintains a persistent representation of the user’s purchasing preferences.

The profile may include:

* Product categories and interests.
* Preferred brands and manufacturers.
* Product sizes and compatibility requirements.
* Budget preferences.
* Preferred materials and technologies.
* Manufacturing preferences.
* Acceptable product conditions.
* Design preferences.
* Durability and repairability expectations.
* Preferred marketplaces.
* Geographic and delivery constraints.
* Explicit exclusions.

Preferences may be global, category-specific, or specific to an individual search intention.

Explicit user requirements must take precedence over inferred preferences.

### 7.2. Search Registry

Users maintain a persistent collection of purchasing intentions.

A search intention describes a desired outcome rather than a single marketplace query.

For example:

Find a lightweight premium down jacket suitable as a replacement for my Rab Zero G, size L. Consider lesser-known manufacturers and second-hand products.

Grail should support:

* Creating and updating search intentions.
* Pausing and resuming searches.
* Assigning priorities.
* Defining budgets and constraints.
* Configuring search frequency.
* Completing or cancelling searches.
* Reviewing previous search results.

A search intention may produce multiple search strategies and marketplace-specific queries.

### 7.3. Targeted Search

Grail searches for specific products or clearly defined product requirements.

It should account for:

* Alternative product names.
* Model numbers.
* Common spelling mistakes.
* Regional naming conventions.
* Different languages.
* Incomplete seller descriptions.
* Product variants.

### 7.4. Alternative Discovery

Grail identifies products that may satisfy the user’s underlying needs better than the originally requested product.

Alternatives may offer:

* Better construction quality.
* Improved functionality.
* Greater durability.
* Better compatibility.
* Lower ownership costs.
* Superior value.

Alternatives must respect mandatory user constraints.

### 7.5. Autonomous Discovery

Grail proactively explores product categories, manufacturers, technologies, and specialized markets relevant to the user.

Unlike targeted search, autonomous discovery does not require the user to identify a specific product in advance.

Potential discoveries include:

* Lesser-known premium manufacturers.
* Previous-generation flagship products.
* Professional equipment available on secondary markets.
* Specialized technical clothing.
* Discontinued but still practical products.
* Exceptional clearance offers.
* Undervalued products with limited market recognition.

Discovery should remain bounded by user-defined interests, budgets, and notification preferences.

### 7.6. Marketplace Intelligence

Grail collects and normalizes relevant information from supported marketplaces and retailers.

It should maintain awareness of:

* Listing identity.
* Product identity.
* Asking price.
* Product condition.
* Seller-provided information.
* Availability.
* Delivery options.
* Listing changes.
* Duplicate or relisted offers.
* Historical observations.

Marketplace access must respect applicable platform restrictions and permitted access methods.

### 7.7. Product Intelligence

Grail builds reusable knowledge about products independently of individual listings.

Product intelligence may include:

* Manufacturer and model identification.
* Technical specifications.
* Materials and manufacturing methods.
* Known strengths and weaknesses.
* Reliability considerations.
* Repairability and spare parts availability.
* Compatibility requirements.
* Product generation and release period.
* Relevant alternatives.
* Supporting evidence and sources.

Product knowledge should be reusable across multiple searches and listings.

### 7.8. Deal Intelligence

Grail evaluates purchasing opportunities using multiple dimensions.

These may include:

* Price relative to comparable offers.
* Estimated market value.
* Product quality.
* Product condition.
* User preference alignment.
* Practical usefulness.
* Expected ownership costs.
* Availability of alternatives.
* Listing credibility.
* Assessment confidence.

The system should explain why an opportunity is considered attractive.

A high original retail price alone must not be sufficient to classify an offer as a good deal.

### 7.9. Availability Verification

Grail distinguishes between recently verified listings, unavailable listings, and listings whose status cannot be determined.

A recommendation should communicate:

* When the listing was last checked.
* Its observed availability status.
* Relevant uncertainty.
* The direct listing URL.

A successful page retrieval does not necessarily establish product availability.

Grail cannot guarantee that an item remains available after verification or that seller-provided information is accurate.

### 7.10. Watchlist and Monitoring

Users may monitor specific products or listings for meaningful changes.

Examples include:

* Price reductions.
* New matching listings.
* Changes in availability.
* Restocked products.
* Newly discovered alternatives.

Notifications should be relevant, deduplicated, and configurable.

### 7.11. Personal Inventory

Grail may maintain information about products already owned by the user.

Inventory awareness should help the system:

* Avoid redundant recommendations.
* Identify meaningful upgrades.
* Evaluate compatibility.
* Suggest useful accessories.
* Identify replacement opportunities.
* Understand existing equipment ecosystems.

### 7.12. Feedback and Personalization

Users should be able to provide feedback on recommendations.

Examples include:

* Interesting.
* Not interesting.
* Too expensive.
* Poor condition.
* Wrong style.
* Already owned.
* Purchased.
* Find similar products.
* Exclude this brand or category.

Feedback should improve future recommendations without silently overriding explicit requirements.

Inferred preferences should remain inspectable and correctable.

## 8. Product Categories

Grail is category-agnostic but initially focuses on areas where product research and second-hand purchasing provide substantial value.

Initial categories include:

| Category | Examples |
| --- | --- |
| Technical clothing | Outdoor shells, insulation, technical trousers |
| Footwear | Hiking, winter, technical and heritage footwear |
| Outdoor equipment | Backpacks, camping equipment, accessories |
| EDC | Bags, organizers, tools, practical accessories |
| Consumer electronics | Computers, mobile devices, wearables |
| Audio | Speakers, headphones, amplifiers, digital audio players |
| Home cinema | Projectors, displays, media players, accessories |
| Gaming | Consoles, controllers, gaming equipment |
| Sports equipment | Snowboarding, wakeboarding, fitness equipment |
| Coffee equipment | Grinders, espresso machines, accessories |
| Heritage products | Durable clothing, tools and household equipment |

The system should support additional categories without requiring a fundamental redesign.

Category-specific knowledge and evaluation criteria may evolve independently.

## 9. Market Coverage

### Initial Market

The initial geographical focus is Ukraine.

Potential sources include:

* OLX.
* Shafa.
* Ukrainian retail stores.
* Ukrainian outlet stores.
* Specialized second-hand marketplaces.
* International retailers offering delivery to Ukraine.

### Future Market Coverage

Future expansion may include European marketplaces, international outlets, manufacturer clearance stores, and additional regional markets.

Source coverage is subject to technical feasibility, access permissions, data quality, and operational reliability.

The product must not assume that every marketplace can be integrated.

## 10. Primary User Scenarios

### Scenario A — Persistent Product Search

The user wants a specific product but is not willing to pay the current market price.

The user creates a search intention with a target budget.

Grail periodically searches supported sources, evaluates new listings, and notifies the user when a suitable opportunity appears.

### Scenario B — Requirement-Based Search

The user wants waterproof, breathable, durable winter footwear but has no specific model in mind.

Grail identifies suitable products, explores relevant manufacturers, and presents verified purchasing opportunities.

### Scenario C — Exceptional Product Discovery

The user has a general interest in high-quality audio equipment.

Grail discovers an undervalued previous-generation premium product and explains why it may be worth considering.

The recommendation includes its limitations, practical relevance, estimated value, and availability.

### Scenario D — Price Monitoring

The user finds an interesting product that is currently overpriced.

Grail monitors the listing and comparable offers.

The user receives a notification when a meaningful purchasing opportunity appears.

### Scenario E — Intelligent Upgrade

The user already owns a product and is considering a replacement.

Grail evaluates potential upgrades against the existing product and recommends only alternatives that provide meaningful improvements.

### Scenario F — Feedback-Driven Discovery

The user rejects a technically capable product because its design does not match their preferences.

Grail records the feedback and adjusts future recommendations while preserving explicit functional requirements.

## 11. Minimum Viable Product

The MVP must deliver a complete, useful, and repeatable purchasing workflow.

It must support:

* A persistent buyer profile.
* Creating and managing search intentions.
* Configurable periodic search execution.
* Integration with at least one permitted and technically viable marketplace or retail source.
* Listing normalization and persistence.
* Duplicate detection.
* Basic product relevance assessment.
* Basic listing availability verification.
* Search result history.
* Prioritized recommendations.
* At least one mechanism for delivering or retrieving recommendations.
* Basic user feedback.
* Execution history and failure visibility.

The MVP should support both specific-product searches and requirement-based searches.

A complete autonomous discovery system is not required for the first release.

### MVP Success Scenario

A user creates a search intention once.

Grail subsequently executes the search without repeated manual instructions, identifies relevant new listings, verifies their observable status, and delivers actionable recommendations without repeatedly presenting the same unchanged offers.

The user can inspect the results, provide feedback, and pause or complete the search.

## 12. Non-Goals

The initial product will not attempt to provide:

* Automated purchasing.
* Autonomous seller communication or negotiation.
* Payment processing.
* Marketplace transaction management.
* Guaranteed product authenticity.
* Guaranteed seller reliability.
* Guaranteed listing availability.
* Universal marketplace coverage.
* Real-time monitoring of every supported source.
* A public marketplace.
* Advertising-driven recommendations.
* Commercial affiliate optimization.
* Large-scale multi-tenant infrastructure.
* A fully autonomous general-purpose shopping agent.

These limitations define the initial product scope rather than permanent restrictions on future development.

## 13. Success Metrics

Grail should be evaluated based on the usefulness and reliability of its recommendations.

| Metric | Definition |
| --- | --- |
| Recommendation relevance | Percentage of evaluated recommendations considered relevant by the user |
| Availability accuracy | Percentage of independently checked recommendations whose availability matches the reported status |
| Verification freshness | Time between the latest availability observation and recommendation delivery |
| Duplicate rate | Percentage of recommendations unnecessarily repeated |
| Discovery usefulness | Percentage of discovery recommendations introducing products the user considers genuinely interesting |
| Search coverage | Ability to identify relevant offers within supported sources |
| Time saved | Estimated reduction in manual marketplace research |
| Search reliability | Percentage of scheduled executions completed successfully |
| Recommendation explainability | Percentage of recommendations supported by understandable reasoning and evidence |
| Operational cost | Infrastructure and model usage costs relative to delivered value |

Initial metric targets should be established after collecting baseline data from real usage.

Purchase volume is not a primary success metric.

## 14. Long-Term Vision

Grail should evolve into a persistent personal product intelligence platform with accumulated market knowledge and an increasingly accurate understanding of individual preferences.

Future capabilities may include:

* Cross-market product knowledge.
* Historical market valuations.
* Advanced product identification.
* Multimodal product analysis.
* Personalized recommendation ranking.
* Autonomous research workflows.
* Adaptive search strategies.
* Inventory-aware purchasing recommendations.
* Long-term product ownership analysis.
* Compatibility and upgrade intelligence.
* Multiple interaction interfaces.
* Support for multiple users.

The long-term product should remain modular, transparent, and controllable.

Its intelligence should improve through accumulated evidence, user feedback, and reusable product knowledge rather than relying exclusively on increasingly powerful language models.

## 15. Product Risks

### Marketplace Accessibility

External platforms may restrict automated access, change their interfaces, or provide incomplete information.

### Data Reliability

Seller descriptions may be inaccurate, misleading, incomplete, or outdated.

### Product Identification

Products may be difficult to identify due to ambiguous names, missing specifications, or incomplete photographs.

### Recommendation Quality

Automated assessments may overestimate product quality, rarity, market value, or relevance.

### Operational Cost

Continuous monitoring and product research may create disproportionate infrastructure and model inference costs.

### Preference Drift

Inferred preferences may become inaccurate or reinforce previous assumptions.

### Excessive Notifications

Overly frequent or low-quality recommendations may reduce trust and increase purchasing pressure.

### Scope Expansion

Supporting too many categories, marketplaces, and capabilities before validating the core workflow may delay delivery of a useful product.

These risks should be addressed through incremental development, measurable evaluations, explicit uncertainty, and continuous user feedback.

## 16. Open Product Questions

The following questions require validation during product development:

* Which marketplace should be integrated first?
* What search frequency provides sufficient value without unnecessary operational cost?
* What constitutes an exceptional deal within different product categories?
* How should mandatory requirements differ from flexible preferences?
* How much autonomy should discovery workflows receive?
* What information should be required before recommending a product?
* How should conflicting evidence be represented?
* How should the system distinguish genuine opportunities from unnecessary purchases?
* Which interaction interface provides the best initial user experience?
* Which product capabilities would justify expanding beyond personal use?

## 17. Product North Star

Find better things, not more things.

Grail succeeds when it helps the user discover exceptional products, recognize genuine value, and make better purchasing decisions with substantially less effort.
