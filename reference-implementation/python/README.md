# SDM Python Reference Validator

A small, specification-oriented reference implementation for the SDM v0.1 Working Draft.
It demonstrates YAML loading, JSON Schema validation, declared Metamodel lookup, local and
cross-Model endpoint resolution, endpoint type constraints, and Metamodel-declared Composition
constraints.

## Quick start

```bash
cd reference-implementation/python
python -m venv .venv
# Windows: .venv\\Scripts\\activate
. .venv/bin/activate
python -m pip install -e '.[dev]'
pytest -q
sdm-validate ../../examples/minimal/minimal-model.yaml
```

Without installing the console script:

```bash
PYTHONPATH=src python -m sdm_validator.cli ../../examples/minimal/minimal-model.yaml
```

## Validation responsibilities

- JSON Schema validates serialized document structure.
- Metamodel loading resolves declared Model, Element, and Relationship Types.
- Semantic validation checks identities, known types, endpoint types, and constraints declared by the Metamodel.
- Reference resolution checks external Model declarations and resolves endpoint Element IDs when the referenced Model is available.
- An unavailable external Model is reported as `Incomplete`, not treated as a confirmed missing Element.

## Scope and limitations

This implementation is a reference prototype, not a complete normative implementation. It supports
pinned external Model references when the referenced Model file is included in the configured Model
catalog. Floating references require a repository-level version policy and are reported as incomplete.
It does not yet implement Property Definition validation, global Participation Cardinality, Type
Inheritance, complete Extension compatibility, CMRS, or Delta processing.
