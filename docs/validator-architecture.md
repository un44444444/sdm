# Reference Validator Architecture

**Status:** Working Draft implementation note

The reference validator is intentionally layered so that serialization, type lookup, reference
resolution, and semantic constraints remain separate responsibilities.

```text
Serialized Model (YAML / JSON)
        |
        v
Document Loader
        |
        v
JSON Schema Validation
        |
        v
Metamodel Dependency Loader
        |
        v
Identity + Type + Relationship Validation
        |
        +---- Model Reference Catalog / Endpoint Resolution
        |
        +---- Metamodel-declared Relationship Constraints
        |
        v
Validation Report (Passed / Failed / Incomplete)
```

## Design rules

1. The validator MUST obtain Model, Element, and Relationship Type definitions from declared Metamodels.
2. The validator MUST NOT infer Composition semantics from a hard-coded Relationship Type identifier.
3. Relationship endpoint constraints are interpreted from `sourceTypes` and `targetTypes` when declared.
4. Composition graph rules are interpreted from the Relationship Type's declared `constraints`.
5. An unavailable external Model is an incomplete resolution result; it is not evidence that the referenced Element does not exist.
6. JSON Schema validates structural shape. Semantic rules remain the responsibility of the semantic validator.

## Current implementation scope

Implemented: YAML/JSON document loading, duplicate YAML key rejection, JSON Schema validation,
Metamodel dependency lookup, Model/Element/Relationship Type lookup, duplicate local identity checks,
relationship endpoint resolution, declared pinned Model reference checks, endpoint type checks,
Composition allowed type pairs, single composite owner, and acyclicity.

Not yet implemented: Property Definition validation, global Participation Cardinality,
transitive Metamodel dependency loading, a floating-reference repository policy, complete Extension
compatibility, full constraint expression evaluation, CMRS, and Delta processing.
