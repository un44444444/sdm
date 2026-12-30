# SDM Foundation Specification v0.1

**Status:** Working Draft · **Version:** 0.1.0-draft

## Scope
Defines Model, Element, identity, metamodel binding, references, views, properties, and validation boundaries.

## Model and Element
A Model is an independently identifiable and evolvable unit of structured design knowledge governed by a declared Metamodel and semantic scope. A Model Element is an independently identifiable semantic object within a Model. They are distinct metamodel concepts; Model MUST NOT be treated as a subtype of Element.

## Identity
Model, Element, Relationship Instance, and Type Definition require stable identities in their declared identity spaces. Identity MUST NOT depend on name, path, display label, or structural position.

## Definition and Reference
Each Element Definition has one authoritative defining Model. Other Models MAY explicitly reference it without creating a new definition. Cross-model Element References identify target Model and Element. Reference is a locating mechanism, not a semantic relationship.

## Membership, Composition, View
Model membership is not software-structure Composition. Composition expresses structural ownership. A View presents selected information and MUST NOT create new Element identities. In this draft, Composition endpoints are defined by the same Model.

## Type System
A Metamodel distinguishes Model Type, Element Type, Relationship Type, and Value Type. A Model declares one Primary Model Type and its Metamodel dependencies.

## Properties
Property Definitions specify Value Type, Cardinality, and Constraints. Validators should distinguish absent, null, empty, defaulted, and explicit values. Null is valid only where allowed.

## Validation
Validation is logically separated into Serialization, Metamodel, and Semantic Validation. Successful parsing does not establish semantic validity; model validation does not establish runtime conformance.

## Evolution boundary
Model Version, Element Identity, and Metamodel Type Version are distinct. Delta representation, resolution, application, conflicts, and evolution records belong to a separate Evolution specification.
