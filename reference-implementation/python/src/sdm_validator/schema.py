import json
from pathlib import Path
from jsonschema import Draft202012Validator


def validate_schema(document, schema_path):
    schema = json.loads(Path(schema_path).read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(document), key=lambda e: list(map(str, e.absolute_path)))
    return [
        {
            "code": "SCHEMA_VALIDATION_ERROR",
            "severity": "Error",
            "target": "/" + "/".join(map(str, error.absolute_path)),
            "message": error.message,
        }
        for error in errors
    ]
