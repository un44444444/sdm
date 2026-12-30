# Machine-readable Metamodels

The YAML files in this directory are machine-readable working drafts of SDM Metamodel definitions.

- `sdm-core.yaml`: foundational Model, Element, Relationship, and Value Type definitions.
- `sdm-application.yaml`: application-architecture extension draft.
- `sdm-behavior.yaml`: behavior-related extension draft.
- `sdm-data.yaml`: data-architecture extension draft.
- `sdm-integration.yaml`: integration-related extension draft.
- `sdm-deployment.yaml`: deployment-related extension draft.

These files are not yet a complete, independently validated encoding of every rule in the specification. In particular, endpoint type matrices, property definitions, composition type-pair constraints, dependency semantics, and extension compatibility need further alignment. Do not infer unspecified semantics from a type name.

The specification text remains the intended semantic authority. Changes to a Metamodel YAML file should be accompanied by corresponding specification updates and validation fixtures.
