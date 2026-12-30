# SDM Conformance Test Fixtures

These fixtures exercise a deliberately limited subset of the SDM v0.1 Working Draft.
They are executable regression fixtures for the current Python reference validator, not a
claim that the validator or the entire specification is fully conformant.

## Expected results

| Fixture | Expected result | Requirement area |
|---|---|---|
| `valid/minimal-model.yaml` | Passed | Minimal serialization and core types |
| `valid/cross-model-reference.yaml` | Passed | Declared pinned Model references and cross-Model endpoint resolution |
| `invalid/duplicate-element-id.yaml` | Failed | Element identity uniqueness |
| `invalid/invalid-composition-pair.yaml` | Failed | Metamodel-declared Composition type pairs |
| `invalid/composition-cycle.yaml` | Failed | Composition acyclicity |
| `invalid/invalid-relationship-target.yaml` | Failed | Relationship target type constraints |

Run the fixtures with:

```bash
cd reference-implementation/python
pytest -q
```

The current tests include these fixture expectations. Additional requirements, especially Property
validation, Participation Cardinality, full Extension compatibility, and global cross-Model
constraints, remain outside this initial fixture set.
