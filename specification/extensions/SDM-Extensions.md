# SDM Extension Mechanism v0.1

**Status:** Working Draft

Extensions may define Model, Element, Relationship, and Value Types; Property Definitions; constraints; and validation rules. An Extension declares stable identity, version, dependencies, defined Types, and extended Types. It MUST NOT silently redefine Core semantics or bypass common Identity, Property, Relationship, Reference, and Validation mechanisms. Models use only explicitly declared Extensions and dependencies. Initial families: Behavior, Data Architecture, Integration, and Deployment.
