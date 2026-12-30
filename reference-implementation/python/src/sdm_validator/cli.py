import argparse
import json
import yaml
from .pipeline import validate_model


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate an SDM v0.1 model")
    parser.add_argument("model")
    parser.add_argument("--schema")
    parser.add_argument("--metamodel-dir")
    parser.add_argument("--model-dir")
    parser.add_argument("--format", choices=["json", "yaml"], default="json")
    args = parser.parse_args(argv)
    result = validate_model(args.model, args.schema, args.metamodel_dir, args.model_dir)
    if args.format == "yaml":
        print(yaml.safe_dump(result, allow_unicode=True, sort_keys=False), end="")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    status = result["validation"]["status"]
    return 0 if status == "Passed" else 1 if status == "Failed" else 2


if __name__ == "__main__":
    raise SystemExit(main())
