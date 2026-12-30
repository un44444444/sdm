# SDM v0.1 Specification Consistency Review

**Status:** Review Record · **Date:** 2026-12-30

## Scope

This review checks the consistency of Foundation, Core Metamodel, Serialization, Core Metamodel YAML, JSON Schema, examples, conformance fixtures, and the Python reference validator. It does not claim complete SDM conformance.

## Consistency findings

| Area | Review result | Remaining work |
|---|---|---|
| Model / Element identity | Consistent at the conceptual level | Define global identity-space rules in a later revision if needed |
| Model Reference vs Relationship | Consistent: references locate; relationships express semantics | Add broader negative reference fixtures |
| Pinned / floating references | Serialization, Schema, and prototype broadly aligned | Floating policy remains intentionally unavailable |
| Composition | Foundation and Core agree on same-Model scope; YAML declares constraints | Verify every allowed pair against richer architecture examples |
| Type namespace | Convention clarified in Core | Consider a formal namespace declaration if multiple namespaces per Metamodel are required |
| Participation Cardinality | Core now defines source/target role shape and incomplete-scope behavior | Validator implementation remains pending |
| Property Definitions | Core describes the contract | YAML definitions, Schema representation, and Validator checks remain pending |
| Conformance | Fixture expectations are documented and executable | Coverage is only a subset of normative requirements |

## Validation boundary

1. JSON Schema validates serialized document shape.
2. Metamodel loading resolves declared type definitions.
3. Semantic validation checks identity, references, endpoint types, and currently implemented relationship constraints.
4. Global cardinality and complete property semantics are not yet implemented.

## Verification performed

- Python reference validator test suite: 16 tests passing.
- All YAML examples: Passed in the current local example catalog.
- Minimal YAML and JSON examples: Passed.
- Conformance fixtures: positive and negative expectations exercised by tests.
- JSON Schema: parsed and used with Draft 2020-12 validation.

## Release blockers

The following remain blockers for claiming a complete v0.1 conformance profile:

- Property Definition validation, including cardinality, nullability, defaults, and Value Type checks.
- Participation Cardinality validation, including correct `Incomplete` outcomes for incomplete global scope.
- Formal Metamodel Definition validation (unique type IDs, required fields, and constraint shape).
- More exhaustive tests for undeclared references, version mismatches, duplicate Model IDs, and malformed Metamodels.

## Decision

Keep SDM v0.1 as a Working Draft. Do not tag a frozen release or claim full conformance until the blockers above are resolved or explicitly excluded from the v0.1 conformance profile.
