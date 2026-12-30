# Repository Structure

This repository separates the normative specification from machine-readable artifacts, examples, tests, and the reference implementation.

| Path | Responsibility | Status |
|---|---|---|
| `specification/` | Human-readable SDM specification drafts | Normative drafts where explicitly stated |
| `metamodels/` | Machine-readable Metamodel definitions | Working drafts; alignment work ongoing |
| `schemas/` | Serialization-level JSON Schema | Structural validation only |
| `examples/` | Illustrative serialized Models | Examples, not conformance fixtures unless stated |
| `tests/conformance/` | Positive and negative conformance fixtures | Initial structure; coverage incomplete |
| `reference-implementation/` | Non-normative implementation used to exercise selected rules | Partial prototype |
| `docs/` | Architecture rationale, status, terminology, and repository guidance | Informative |

## Source-of-truth order

1. The specification documents define intended normative semantics.
2. Machine-readable Metamodels and schemas encode the portions they explicitly support.
3. Conformance fixtures test declared requirements.
4. The reference implementation demonstrates selected validation behavior; it does not redefine the specification.

If these artifacts disagree, do not assume the implementation is authoritative. Report the inconsistency and resolve it through a specification change followed by synchronized artifact updates.

## Release discipline

A release candidate should verify at least:

- normative text, YAML Metamodels, JSON Schema, and examples use consistent names and semantics;
- every claimed conformance rule has an appropriate fixture or is explicitly marked unimplemented;
- tests run from a clean checkout using documented commands;
- no generated caches, local environments, credentials, or machine-specific files are committed.
