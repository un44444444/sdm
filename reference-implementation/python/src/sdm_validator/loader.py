from pathlib import Path
import yaml


class DuplicateKeyError(ValueError):
    pass


class UniqueKeyLoader(yaml.SafeLoader):
    pass


def _construct_mapping(loader, node, deep=False):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, str):
            raise DuplicateKeyError(f"Mapping keys must be strings: {key!r}")
        if key in mapping:
            raise DuplicateKeyError(f"Duplicate YAML key: {key}")
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping
)


def load_yaml(path):
    with Path(path).open("r", encoding="utf-8") as stream:
        return yaml.load(stream, Loader=UniqueKeyLoader)
