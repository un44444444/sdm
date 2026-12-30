# SDM — Software Design Model

**An Open Specification for Software Design Modeling**

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE) [![Status: Working Draft](https://img.shields.io/badge/Status-Working%20Draft-orange.svg)]

SDM is an implementation-independent specification for describing software design knowledge as structured, typed, verifiable, and evolvable models.

> **Specification First. Reference Implementation Second.**

## Principles
- Implementation-independent design knowledge.
- Unified foundations, independent domain semantics.
- Explicit relationships between models.
- Stable identity independent of names and paths.
- Minimal Core with declared Extensions.
- Machine-verifiable serialization and semantics.

## Status
This repository is an initial **v0.1.0 Working Draft**, not a finalized standard or complete conformance profile. See [Architecture Baseline](docs/architecture-baseline.md), [Implementation Status](docs/implementation-status.md), and [Roadmap](ROADMAP.md).

## Start here
1. [Architecture Baseline](docs/architecture-baseline.md)
2. [Foundation Specification](specification/foundation/SDM-Foundation.md)
3. [Core Metamodel](specification/core/SDM-Core-Metamodel.md)
4. [Serialization Contract](specification/serialization/SDM-Serialization.md)
5. [Examples](examples/README.md)
6. [Reference Validator](reference-implementation/python/README.md)

## Layout
See [Repository Structure](docs/repository-structure.md) for directory responsibilities and source-of-truth guidance.

`specification/` normative drafts · `metamodels/` machine-readable definitions · `schemas/` JSON Schema · `examples/` models · `reference-implementation/` prototype · `tests/` test guidance · `docs/` project documentation.

## Quick start
```bash
cd reference-implementation/python
python -m pip install -e ".[dev]"
sdm-validate ../../examples/minimal/minimal-model.yaml --metamodel ../../metamodels/sdm-core.yaml
pytest
```
The validator implements only a documented subset; passing it is not proof of full SDM conformance.

## License
The entire repository—Specification documents, YAML/JSON Schema, examples, reference implementation, and tests—is licensed under [Apache-2.0](LICENSE), unless a file explicitly states otherwise.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Normative proposals should include motivation, semantics, examples, compatibility impact, and tests.
