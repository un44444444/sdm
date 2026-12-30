from pathlib import Path
import copy
import yaml
from sdm_validator.pipeline import validate_model
from sdm_validator.loader import load_yaml

ROOT = Path(__file__).resolve().parents[3]
EXAMPLES = ROOT / "examples"
SCHEMA = ROOT / "schemas/sdm-model.schema.json"
METAMODELS = ROOT / "metamodels"


def validate_doc(tmp_path, document, model_dir=EXAMPLES):
    path = tmp_path / "model.yaml"
    path.write_text(yaml.safe_dump(document, sort_keys=False), encoding="utf-8")
    return validate_model(path, SCHEMA, METAMODELS, model_dir)["validation"]


def test_minimal_yaml_passes():
    result = validate_model(EXAMPLES / "minimal/minimal-model.yaml", SCHEMA, METAMODELS, EXAMPLES)["validation"]
    assert result["status"] == "Passed"


def test_minimal_json_passes():
    result = validate_model(EXAMPLES / "minimal/minimal-model.json", SCHEMA, METAMODELS, EXAMPLES)["validation"]
    assert result["status"] == "Passed"


def test_duplicate_element_identity_fails(tmp_path):
    doc = load_yaml(EXAMPLES / "minimal/minimal-model.yaml")
    doc["model"]["elements"].append(copy.deepcopy(doc["model"]["elements"][0]))
    result = validate_doc(tmp_path, doc)
    assert result["status"] == "Failed"
    assert any(x["code"] == "DUPLICATE_ELEMENT_ID" for x in result["findings"])


def test_unknown_element_type_fails(tmp_path):
    doc = load_yaml(EXAMPLES / "minimal/minimal-model.yaml")
    doc["model"]["elements"][0]["type"] = "unknown:Ghost"
    result = validate_doc(tmp_path, doc)
    assert result["status"] == "Failed"
    assert any(x["code"] == "UNKNOWN_ELEMENT_TYPE" for x in result["findings"])


def test_invalid_composition_type_pair_fails(tmp_path):
    doc = load_yaml(EXAMPLES / "minimal/minimal-model.yaml")
    doc["model"]["relationships"][0]["source"] = "product-module"
    doc["model"]["relationships"][0]["target"] = "retail-system"
    result = validate_doc(tmp_path, doc)
    assert result["status"] == "Failed"
    assert any(x["code"] == "INVALID_COMPOSITION_TYPE_PAIR" for x in result["findings"])


def test_composition_cycle_fails(tmp_path):
    doc = load_yaml(EXAMPLES / "minimal/minimal-model.yaml")
    doc["model"]["relationships"].append({
        "id": "cycle", "type": "sdm-core:Composition",
        "source": "product-module", "target": "retail-system",
    })
    result = validate_doc(tmp_path, doc)
    assert result["status"] == "Failed"
    assert any(x["code"] == "COMPOSITION_CYCLE" for x in result["findings"])


def test_missing_external_model_is_incomplete(tmp_path):
    doc = load_yaml(EXAMPLES / "microservices/microservices.yaml")
    doc["model"]["relationships"].append({
        "id": "external-use", "type": "sdm-core:Uses", "source": "retail-platform",
        "target": {"modelId": "not-loaded", "elementId": "service-component"},
    })
    doc["model"]["references"]["models"].append({
        "modelId": "not-loaded", "version": {"mode": "pinned", "value": "1.0"}
    })
    result = validate_doc(tmp_path, doc)
    assert result["status"] == "Incomplete"
    assert any(x["code"] == "UNRESOLVED_MODEL_REFERENCE" for x in result["findings"])


def test_cross_model_endpoint_resolves(tmp_path):
    doc = load_yaml(EXAMPLES / "microservices/microservices.yaml")
    doc["model"]["relationships"].append({
        "id": "inventory-use", "type": "sdm-core:Uses", "source": "retail-platform",
        "target": {"modelId": "inventory-service-design", "elementId": "inventory-api"},
    })
    result = validate_doc(tmp_path, doc)
    assert result["status"] == "Passed"


def test_external_composition_is_rejected(tmp_path):
    doc = load_yaml(EXAMPLES / "microservices/microservices.yaml")
    doc["model"]["relationships"].append({
        "id": "external-composition", "type": "sdm-core:Composition", "source": "retail-platform",
        "target": {"modelId": "inventory-service-design", "elementId": "inventory-api"},
    })
    result = validate_doc(tmp_path, doc)
    assert result["status"] == "Failed"
    assert any(x["code"] == "CROSS_MODEL_COMPOSITION_NOT_SUPPORTED" for x in result["findings"])


def test_cli_exit_codes():
    import os
    import subprocess
    import sys
    cli_root = ROOT / "reference-implementation/python"
    valid = subprocess.run(
        [sys.executable, "-m", "sdm_validator.cli", str(EXAMPLES / "minimal/minimal-model.yaml")],
        cwd=cli_root, env={**os.environ, "PYTHONPATH": str(cli_root / "src")}, capture_output=True, text=True,
    )
    assert valid.returncode == 0, valid.stdout + valid.stderr


def test_all_yaml_examples_pass():
    for path in EXAMPLES.rglob("*.yaml"):
        result = validate_model(path, SCHEMA, METAMODELS, EXAMPLES)["validation"]
        assert result["status"] == "Passed", (path, result["findings"])


def test_model_reference_requires_version_policy(tmp_path):
    doc = load_yaml(EXAMPLES / "microservices/microservices.yaml")
    del doc["model"]["references"]["models"][0]["version"]
    result = validate_doc(tmp_path, doc)
    assert result["status"] == "Failed"
    assert any(x["code"] == "SCHEMA_VALIDATION_ERROR" for x in result["findings"])


def test_exposes_requires_interface_target(tmp_path):
    doc = load_yaml(EXAMPLES / "minimal/minimal-model.yaml")
    doc["model"]["relationships"].append({
        "id": "invalid-exposes", "type": "sdm-core:Exposes",
        "source": "retail-app", "target": "product-module",
    })
    result = validate_doc(tmp_path, doc)
    assert result["status"] == "Failed"
    assert any(x["code"] == "INVALID_RELATIONSHIP_ENDPOINT_TYPE" for x in result["findings"])


def test_conformance_fixture_expectations():
    fixture_root = ROOT / "tests/conformance"
    for path in (fixture_root / "valid").glob("*.yaml"):
        result = validate_model(path, SCHEMA, METAMODELS, EXAMPLES)["validation"]
        assert result["status"] == "Passed", (path, result["findings"])
    for path in (fixture_root / "invalid").glob("*.yaml"):
        result = validate_model(path, SCHEMA, METAMODELS, EXAMPLES)["validation"]
        assert result["status"] == "Failed", (path, result["findings"])


def test_undeclared_external_model_reference_fails(tmp_path):
    doc = load_yaml(EXAMPLES / "microservices/microservices.yaml")
    doc["model"]["relationships"].append({
        "id": "undeclared-use", "type": "sdm-core:Uses", "source": "retail-platform",
        "target": {"modelId": "not-declared", "elementId": "api"},
    })
    result = validate_doc(tmp_path, doc)
    assert result["status"] == "Failed"
    assert any(x["code"] == "UNDECLARED_MODEL_REFERENCE" for x in result["findings"])


def test_pinned_model_version_mismatch_fails(tmp_path):
    doc = load_yaml(EXAMPLES / "microservices/microservices.yaml")
    doc["model"]["references"]["models"][0]["version"]["value"] = "9.9"
    result = validate_doc(tmp_path, doc)
    assert result["status"] == "Failed"
    assert any(x["code"] == "PINNED_MODEL_VERSION_MISMATCH" for x in result["findings"])
