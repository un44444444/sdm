from . import __version__


def build_report(document, schema_findings, semantic_findings, resolved_references=None):
    findings = schema_findings + semantic_findings
    incomplete = any(item.get("incomplete") for item in findings)
    failed = any(item["severity"] == "Error" and not item.get("incomplete") for item in findings)
    status = "Failed" if failed else "Incomplete" if incomplete else "Passed"
    model = document.get("model", {}) if isinstance(document, dict) else {}
    return {
        "validation": {
            "target": {"modelId": model.get("id"), "modelVersion": model.get("version")},
            "schemaStatus": "Failed" if schema_findings else "Passed",
            "semanticStatus": "Failed" if failed else "Incomplete" if incomplete else "Passed",
            "status": status,
            "validator": {"name": "sdm-reference-validator", "version": __version__},
            "resolvedReferences": resolved_references or [],
            "findings": [dict(id=f"finding-{i:04d}", **item) for i, item in enumerate(findings, 1)],
        }
    }
