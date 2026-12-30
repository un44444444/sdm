from pathlib import Path
from .loader import load_yaml
from .schema import validate_schema
from .metamodel import MetamodelCatalog
from .semantic import validate_semantics
from .report import build_report


def validate_model(path, schema_path=None, metamodel_dir=None, model_dir=None):
    path = Path(path)
    root = Path(__file__).resolve().parents[4]
    schema_path = Path(schema_path or root / "schemas/sdm-model.schema.json")
    metamodel_dir = Path(metamodel_dir or root / "metamodels")
    model_dir = Path(model_dir or root / "examples")
    try:
        document = load_yaml(path)
    except Exception as exc:
        finding = {"code": "DOCUMENT_LOAD_ERROR", "severity": "Error", "target": str(path), "message": str(exc)}
        return build_report({}, [finding], [])

    schema_findings = validate_schema(document, schema_path)
    if schema_findings:
        return build_report(document, schema_findings, [])

    catalog = {}
    duplicate_models = set()
    for candidate in sorted(Path(model_dir).rglob("*.yaml")):
        try:
            item = load_yaml(candidate)["model"]
        except Exception:
            continue
        key = item["id"]
        if key in catalog:
            duplicate_models.add(key)
        else:
            catalog[key] = item
    current = document["model"]
    catalog[current["id"]] = current
    semantic_findings = []
    for mid in sorted(duplicate_models):
        semantic_findings.append({"code": "DUPLICATE_MODEL_ID_IN_CATALOG", "severity": "Error", "target": mid, "message": f"Multiple loaded models use Model ID {mid}."})

    # Model-level declarations are checked before endpoint resolution.
    declared = {}
    resolved_references = []
    for declaration in current.get("references", {}).get("models", []):
        mid = declaration["modelId"]
        if mid in declared:
            semantic_findings.append({"code": "DUPLICATE_MODEL_REFERENCE", "severity": "Error", "target": f"references/models/{mid}", "message": f"Model {mid} is declared more than once."})
        declared[mid] = declaration
    for mid, declaration in declared.items():
        version_spec = declaration.get("version")
        if version_spec is None:
            semantic_findings.append({"code": "MODEL_REFERENCE_VERSION_UNSPECIFIED", "severity": "Error", "target": f"references/models/{mid}", "message": "A Model Reference must declare a pinned or floating version policy.", "incomplete": True})
            resolved_references.append({"modelId": mid, "requestedMode": "unspecified", "status": "PolicyUnspecified"})
            continue
        if mid not in catalog:
            semantic_findings.append({"code": "UNRESOLVED_MODEL_REFERENCE", "severity": "Error", "target": f"references/models/{mid}", "message": f"Referenced Model {mid} is not loaded.", "incomplete": True})
            resolved_references.append({"modelId": mid, "requestedMode": version_spec["mode"], "status": "Unresolved"})
            continue
        if version_spec["mode"] == "pinned" and str(catalog[mid]["version"]) != str(version_spec.get("value")):
            semantic_findings.append({"code": "PINNED_MODEL_VERSION_MISMATCH", "severity": "Error", "target": f"references/models/{mid}", "message": f"Requested version {version_spec.get('value')} but loaded {catalog[mid]['version']}."})
            resolved_references.append({"modelId": mid, "requestedMode": "pinned", "requestedVersion": version_spec.get("value"), "resolvedVersion": str(catalog[mid]["version"]), "status": "VersionMismatch"})
        elif version_spec["mode"] == "floating":
            semantic_findings.append({"code": "FLOATING_REFERENCE_POLICY_UNAVAILABLE", "severity": "Error", "target": f"references/models/{mid}", "message": "A repository-level current-version policy is not configured.", "incomplete": True})
            resolved_references.append({"modelId": mid, "requestedMode": "floating", "resolvedVersion": str(catalog[mid]["version"]), "status": "PolicyUnavailable"})
        else:
            resolved_references.append({"modelId": mid, "requestedMode": "pinned", "requestedVersion": version_spec.get("value"), "resolvedVersion": str(catalog[mid]["version"]), "status": "Resolved"})
    for rel in current.get("relationships", []):
        for role in ("source", "target"):
            ref = rel[role]
            mid = ref.get("modelId", current["id"]) if isinstance(ref, dict) else current["id"]
            if mid != current["id"] and mid not in declared:
                semantic_findings.append({"code": "UNDECLARED_MODEL_REFERENCE", "severity": "Error", "target": f"relationships/{rel['id']}/{role}", "message": f"External Model {mid} is not declared in model.references.models."})
            elif mid != current["id"] and mid not in catalog:
                semantic_findings.append({"code": "UNRESOLVED_MODEL_REFERENCE", "severity": "Error", "target": f"relationships/{rel['id']}/{role}", "message": f"Referenced Model {mid} is not loaded.", "incomplete": True})
            elif mid != current["id"] and mid in declared:
                spec = declared[mid].get("version")
                if spec is not None and spec["mode"] == "pinned" and str(catalog[mid]["version"]) != str(spec.get("value")):
                    semantic_findings.append({"code": "PINNED_MODEL_VERSION_MISMATCH", "severity": "Error", "target": f"references/models/{mid}", "message": f"Requested version {spec.get('value')} but loaded {catalog[mid]['version']}."})

    metamodels = MetamodelCatalog(metamodel_dir)
    semantic_findings.extend(validate_semantics(document, metamodels, catalog))
    return build_report(document, schema_findings, semantic_findings, resolved_references)
