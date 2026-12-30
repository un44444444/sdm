from pathlib import Path
from .loader import load_yaml


class MetamodelCatalog:
    """Loads declared Metamodel definitions and builds type indexes."""

    def __init__(self, directory):
        self.available = {}
        for path in sorted(Path(directory).glob("*.yaml")):
            item = load_yaml(path)
            self.available[(item["id"], str(item["version"]))] = item

    def load_dependencies(self, model):
        loaded, findings = [], []
        for dep in model.get("metamodels", []):
            key = (dep["id"], str(dep["version"]))
            registry = self.available.get(key)
            if registry is None:
                findings.append({
                    "code": "INCOMPLETE_METAMODEL_DEPENDENCY",
                    "severity": "Error",
                    "target": dep["id"],
                    "message": f"Metamodel dependency {key[0]}@{key[1]} is unavailable.",
                    "incomplete": True,
                })
            else:
                loaded.append(registry)
        return loaded, findings

    @staticmethod
    def indexes(registries):
        model_types, element_types, relationship_types, value_types = {}, {}, {}, {}
        for registry in registries:
            key = (registry["id"], str(registry["version"]))
            for definition in registry.get("modelTypes", []):
                type_id = definition if isinstance(definition, str) else definition["id"]
                model_types[type_id] = key
            for definition in registry.get("elementTypes", []):
                type_id = definition if isinstance(definition, str) else definition["id"]
                element_types[type_id] = (key, definition)
            for definition in registry.get("relationshipTypes", []):
                type_id = definition if isinstance(definition, str) else definition["id"]
                relationship_types[type_id] = (key, {} if isinstance(definition, str) else definition)
            for definition in registry.get("valueTypes", []):
                type_id = definition if isinstance(definition, str) else definition["id"]
                value_types[type_id] = (key, definition)
        return model_types, element_types, relationship_types, value_types
