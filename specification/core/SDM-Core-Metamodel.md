# SDM Core Metamodel Specification v0.1

**Status:** Working Draft · **Version:** 0.1.0-draft · **Normative scope:** Core type definitions and relationship semantics

## 1. Purpose and design principles

This specification defines the minimal, implementation-independent semantic types shared by SDM models. It follows these principles:

1. Unified foundations; independent domain semantics; explicit model relationships.
2. Metamodel definitions are the authority for type and relationship semantics.
3. A validator MUST interpret declared metamodel constraints rather than infer semantics from type names.
4. Core MUST remain small. Specialized concepts belong in extensions unless they are required across materially different design domains.
5. A type declaration defines semantics; a serialized instance supplies values and references.

## 2. Metamodel type categories

A Metamodel Definition MUST distinguish the following type categories. They share identity and versioning mechanisms but are not interchangeable.

- **Model Type**: classifies the semantic responsibility of a Model.
- **Element Type**: classifies a Model Element.
- **Relationship Type**: classifies a directed relationship between two endpoints.
- **Value Type**: defines the value domain of a Property.

A type definition MUST have a stable, namespace-qualified `id`. For this Core Metamodel, the namespace prefix (for example, `sdm-core:`) MUST correspond to the Metamodel Definition identifier (`sdm-core`). A Metamodel Definition MUST have its own identity and version. Type inheritance is not required by v0.1.

## 3. Metamodel Definition structure

A Core Metamodel Definition uses the following top-level sections:

| Field | Required | Meaning |
|---|---:|---|
| `id` | MUST | Stable Metamodel Definition identifier |
| `version` | MUST | Metamodel Definition version |
| `kind` | MUST | Literal `Metamodel` |
| `status` | SHOULD | Lifecycle status, e.g. `working-draft` |
| `modelTypes` | MUST | Model Type definitions |
| `elementTypes` | MUST | Element Type definitions |
| `relationshipTypes` | MUST | Relationship Type definitions |
| `valueTypes` | MUST | Value Type definitions |

Every type definition MUST contain `id` and SHOULD contain a human-readable `description`. IDs MUST be unique within the applicable type identity space. A type ID MUST be namespace-qualified so that definitions from different Metamodels can coexist.

## 4. Element Type Definition

An Element Type Definition MUST contain:

| Field | Required | Meaning |
|---|---:|---|
| `id` | MUST | Stable type identifier |
| `description` | SHOULD | Semantic definition |
| `properties` | MAY | Property Definitions owned by this Element Type |
| `constraints` | MAY | Declarative constraints supported by the metamodel contract |

An Element Type defines the meaning of an Element, not its implementation form, source-code representation, deployment location, or runtime instance.

### 4.1 Property Definition

A Property Definition MUST contain `id`, `valueType`, and `cardinality`. It SHOULD contain `description`; it MAY contain `nullable`, `default`, and `constraints`.

`cardinality` MUST use one of `0..1`, `1..1`, `0..*`, or `1..*`. A `1..1` Property MUST be present. A `0..1` Property MAY be absent. A multi-valued Property MUST serialize as an array, including when empty. Null is invalid unless `nullable: true`. A default MUST conform to the declared Value Type and constraints.

Absent, Null, Empty, Defaulted, and Explicit are distinct semantic states. Defaulted is an evaluation result, not a separate serialized primitive.

## 5. Relationship Type Definition

A Relationship Type Definition MUST contain:

| Field | Required | Meaning |
|---|---:|---|
| `id` | MUST | Stable relationship type identifier |
| `description` | SHOULD | Relationship semantics |
| `sourceRole` | MUST | Semantic role of the source endpoint |
| `targetRole` | MUST | Semantic role of the target endpoint |
| `sourceTypes` | MAY | Allowed Element Types for source |
| `targetTypes` | MAY | Allowed Element Types for target |
| `participation` | MAY | Per-element participation cardinality |
| `properties` | MAY | Relationship Property Definitions |
| `constraints` | MAY | Declarative relationship constraints |

When `sourceTypes` or `targetTypes` is omitted, the endpoint is not restricted by that field at the Core Metamodel level. A validator MUST NOT infer endpoint restrictions from the relationship's name or role label.

A Relationship Instance MUST have one source and one target. The source and target are ordered and MUST NOT be treated as interchangeable. The Relationship Instance has its own identity and is defined by exactly one Model. Each endpoint MUST be either a local Element ID or an explicit external Element Reference, subject to the rules in the Foundation and Serialization specifications.

### 5.1 Participation cardinality

`participation` describes how many instances of this Relationship Type a single Element may participate in, separately for the source and target roles. It does not describe the number of endpoints in one Relationship Instance.

The `participation` value MUST be an object with optional `source` and `target` members; each present member MUST be one of `0..1`, `1..1`, `0..*`, or `1..*`. A missing role member is unconstrained. If `participation` is omitted, both roles are unconstrained by this field. Validation scope MUST be explicit: local participation can be checked within one Model; global participation across Models requires a complete and resolvable reference set. An unresolved external reference MUST NOT be treated as proof that a global cardinality constraint is satisfied or violated. Until a complete Model scope is available, a validator MUST report global participation as `Incomplete` rather than `Passed` or `Failed`.

## 6. Composition

Composition is a specialized Relationship Type expressing structural whole-part ownership. Its source role is `whole`; its target role is `part`.

A Composition Relationship Type Definition MUST declare the following members within its `constraints` object:

- `sameModelEndpoints: true`;
- `acyclic: true`;
- `singleCompositeOwner: true`;
- `allowedTypePairs`, containing explicit `{whole, part}` Element Type pairs.

Both endpoints MUST be locally defined in the same Model. A Part MUST have at most one Composite Owner within that Model's Composition graph. The graph MUST be acyclic. Recursive composition is permitted only when the relevant type pair is explicitly declared.

Composition does not imply cascading deletion, runtime lifecycle coupling, deployment containment, data ownership, exclusive usage, or physical storage containment.

### 6.1 Initial Core allowed type pairs (proposed)

The following pairs are the conservative working baseline for v0.1. They remain subject to validation against examples before the specification is frozen:

| Whole | Part | Status |
|---|---|---|
| SoftwareSystem | SoftwareSystem | Proposed |
| SoftwareSystem | Application | Proposed |
| Application | Module | Proposed |
| Application | Component | Proposed; requires justification in a model |
| Module | Module | Proposed |
| Module | Component | Proposed |
| Component | Component | Proposed; requires justification in a model |

No other pair is permitted by this initial Core definition. Extensions MAY define additional Composition relationship types or explicitly extend permitted pairs only under the extension compatibility rules. Interface and Operation are not included as Composition parts in this draft.

## 7. Core Element Types

The Core defines the following candidate Element Types. The descriptions are semantic boundaries, not required property schemas.

| Category | Type | Definition |
|---|---|---|
| Structural | SoftwareSystem | Software entity with an identifiable boundary and intended capabilities. |
| Structural | Application | Design unit organizing functionality and responsibilities to support capabilities. |
| Structural | Module | Design unit encapsulating cohesive responsibilities within a logical boundary. |
| Structural | Component | Design unit encapsulating cohesive responsibilities and providing or consuming capabilities. |
| Structural | Interface | Interaction boundary defining capabilities provided or required. |
| Behavioral | Behavior | Definition of software behavior under specified conditions. |
| Behavioral | Action | Execution unit within a software behavior. |
| Behavioral | State | Semantic state a modeled software object may occupy. |
| Behavioral | Event | Definition of a semantically meaningful occurrence in a software system. |
| Interaction and Contract | Operation | Callable capability defined by an Interface. |
| Interaction and Contract | Interaction | Structured description of collaboration among software participants. |
| Interaction and Contract | Message | Definition of information exchanged between participants. |
| Interaction and Contract | Contract | Independently identifiable obligations and constraints governing a capability or interaction. |
| Governance | Constraint | Condition a modeled element, relationship, behavior, or contract must satisfy. |
| Governance | QualityAttribute | Desired quality characteristic of a system or design. |
| Governance | ArchitectureDecision | Record of a design problem, decision, and rationale. |

These types do not imply a mandatory hierarchy. Application is not necessarily a DDD Bounded Context or deployment unit; Module is not necessarily a package or microservice; Component is not necessarily a programming-language class; Interface is not necessarily a network endpoint.

## 8. Core Relationship Types

The Core defines the following candidate Relationship Types:

| Type | Source role | Target role | Semantics |
|---|---|---|---|
| Composition | whole | part | Structural ownership, subject to Section 6. |
| Uses | consumer | provider | Source uses a capability provided by Target. |
| DependsOn | dependent | dependency | Source design or intended correct operation relies on Target. |
| Exposes | exposer | interface | Source exposes Target as an interaction boundary. |
| Requires | consumer | requiredInterface | Source requires Target Interface. |
| Realizes | realization | definition | Source provides a design realization of Target definition. |
| ParticipatesIn | participant | interaction | Source participates in Target Interaction. |

`Exposes` and `Requires` MUST target Interface. `ParticipatesIn` MUST target Interaction. Source endpoint matrices for these and other non-Composition relationships are intentionally not fully constrained in this draft; a Metamodel Definition MAY narrow them with `sourceTypes` and `targetTypes`. `Uses` and `DependsOn` are distinct and MAY coexist. `Realizes` does not prove implementation completion or conformance.

## 9. Core Value Types

The Core Value Type set is intentionally small:

- Primitive: String, Boolean, Integer, Decimal, Date, Time, DateTime, Duration, URI.
- Enumeration: a finite set of named literals.
- Structured: a named structure composed of typed fields.

A Value Type has no independent Model Element identity. A value that needs independent identity, references, or lifecycle MUST be modeled as an Element.

## 10. Validation responsibilities

A conforming validator MUST distinguish at least:

1. Serialization validation: document shape and data types.
2. Metamodel validation: declared types, property definitions, and metamodel-level constraints.
3. Semantic validation: identity uniqueness, endpoint resolution, endpoint type constraints, participation cardinality, Composition ownership, and Composition acyclicity.

A validator MUST be driven by the loaded Metamodel Definition. It MUST NOT use hard-coded type-name checks as the source of semantic rules. Specialized constraint languages and runtime conformance are outside this draft.

## 11. Explicitly deferred topics

Type inheritance, multi-ended relationships, full constraint expression language, workflow/state-machine semantics, complete interface schema semantics, CMRS, Delta algebra, and runtime conformance are deferred. Their omission does not prohibit extension-based modeling.

## 12. Conformance status

This document is a Working Draft. The type inventory and initial Composition pairs are candidate Core definitions and MUST be validated against the published examples and conformance fixtures before a frozen v0.1 release.
