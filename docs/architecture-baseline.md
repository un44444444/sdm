# SDM Architecture Baseline

**Status:** Working Draft · **Version:** 0.1.0-draft

SDM is an implementation-independent specification for structured software design knowledge. It occupies the Design phase between Analysis/Business Knowledge Modeling and Implementation/Engineering Realization.

## Lifecycle
- **Analysis:** defines the business world through implementation-independent Business Knowledge Models.
- **Design:** defines the intended software world through one or more Software Design Models.
- **Implementation:** realizes designs as engineering specifications, code, data structures, tests, and deployment artifacts.

## Model, View, Artifact
- Model: structured semantic design knowledge with identity, metamodel binding, scope, and lifecycle.
- View: selected presentation of model information for a viewpoint.
- Artifact: diagram, document, schema, report, or other output.
A diagram is not automatically a Model. Views do not create new Element identities.

## Architecture
1. Modeling Foundation: Model, Element, Identity, Reference, Version.
2. Type System: Model Type, Element Type, Relationship Type, Value Type.
3. Model Definition: Elements, Relationships, Properties, References.
4. Domain Extensions: specialized modeling semantics.
5. Concrete Design Models: application, behavior, data, integration, deployment.

**Core principle:** Unified foundations, independent domain semantics, explicit model relationships.

A Model is responsible for design knowledge within its declared scope. External design knowledge is referenced explicitly rather than implicitly absorbed. SDM does not prescribe a programming language, architecture style, diagram notation, runtime platform, or complete requirements process.
