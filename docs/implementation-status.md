# Implementation Status

This document describes the current repository snapshot. It is not a claim of full SDM conformance.

| Area | Status |
|---|---|
| Foundation | Working Draft |
| Core Metamodel | Working Draft; core type definitions and Composition constraints are represented in YAML |
| Serialization | Working Draft; pinned/floating Model Reference policy is specified |
| Extensions | Initial catalog/stubs; extension semantics remain incomplete |
| Evolution | Deferred outline |
| Conformance | Initial executable positive/negative fixture set |
| CMRS | Boundary described; separate specification pending |
| JSON Schema | Structural validation for current serialization contract |
| Python Reference Validator | Prototype: schema, declared Metamodel types, endpoint resolution, selected relationship constraints |
| Examples | Minimal, modular monolith, microservices, and enterprise integration examples; cross-Model examples include external Model fixtures |

## Verified in this repository snapshot

- Python reference validator test suite: 14 tests passing.
- All YAML examples and their external Model fixtures: validation status `Passed`.
- Minimal YAML and JSON examples: validation status `Passed`.
- JSON Schema parses as JSON and is used with Draft 2020-12 validation.

These checks cover only implemented behavior. They do not establish complete normative conformance.

## Known limitations

Property Definition validation, global Participation Cardinality, transitive Metamodel dependency
loading, a repository-level floating-reference policy, complete Extension compatibility, full
constraint expression evaluation, CMRS, and Delta processing are not implemented.
