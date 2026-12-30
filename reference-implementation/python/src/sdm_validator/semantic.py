from collections import defaultdict


def _endpoint(value, current_model_id):
    if isinstance(value, str):
        return current_model_id, value
    return value.get("modelId", current_model_id), value["elementId"]


def _finding(code, target, message, incomplete=False):
    item = {"code": code, "severity": "Error", "target": target, "message": message}
    if incomplete:
        item["incomplete"] = True
    return item


def validate_semantics(document, metamodels, catalog):
    model = document["model"]
    model_id = model["id"]
    findings = []
    registries, dependency_findings = metamodels.load_dependencies(model)
    findings.extend(dependency_findings)
    allowed = {(r["id"], str(r["version"])) for r in registries}
    model_types, element_types, relationship_types, _ = metamodels.indexes(registries)

    if model.get("primaryType") not in model_types or model_types.get(model.get("primaryType")) not in allowed:
        findings.append(_finding("UNKNOWN_MODEL_TYPE", "model.primaryType", f"Primary Model Type {model.get('primaryType')} is not defined by a declared Metamodel."))

    elements = {}
    for element in model.get("elements", []):
        eid = element["id"]
        if eid in elements:
            findings.append(_finding("DUPLICATE_ELEMENT_ID", f"elements/{eid}", f"Duplicate Element ID: {eid}"))
        else:
            elements[eid] = element
        provider = element_types.get(element.get("type"))
        if provider is None or provider[0] not in allowed:
            findings.append(_finding("UNKNOWN_ELEMENT_TYPE", f"elements/{eid}/type", f"Element Type {element.get('type')} is not available from declared Metamodel dependencies."))

    rel_ids, owners = set(), {}
    graph = defaultdict(list)
    for rel in model.get("relationships", []):
        rid = rel["id"]
        if rid in rel_ids:
            findings.append(_finding("DUPLICATE_RELATIONSHIP_ID", f"relationships/{rid}", f"Duplicate Relationship ID: {rid}"))
        rel_ids.add(rid)
        type_entry = relationship_types.get(rel.get("type"))
        if type_entry is None or type_entry[0] not in allowed:
            findings.append(_finding("UNKNOWN_RELATIONSHIP_TYPE", f"relationships/{rid}/type", f"Relationship Type {rel.get('type')} is not available from declared Metamodel dependencies."))
            continue
        definition = type_entry[1]
        resolved = []
        for role in ("source", "target"):
            mid, eid = _endpoint(rel[role], model_id)
            target_model = catalog.get(mid)
            if target_model is None:
                findings.append(_finding("UNRESOLVED_MODEL_REFERENCE", f"relationships/{rid}/{role}", f"Referenced Model {mid} is not loaded; endpoint resolution is incomplete.", True))
                resolved.append((mid, eid, None))
                continue
            target_element = next((e for e in target_model.get("elements", []) if e.get("id") == eid), None)
            if target_element is None:
                findings.append(_finding("ELEMENT_NOT_FOUND", f"relationships/{rid}/{role}", f"Element {eid} was not found in Model {mid}."))
                resolved.append((mid, eid, None))
                continue
            resolved.append((mid, eid, target_element))

        if not all(item[2] is not None for item in resolved):
            continue
        source_type, target_type = resolved[0][2]["type"], resolved[1][2]["type"]
        source_allowed = definition.get("sourceTypes")
        target_allowed = definition.get("targetTypes")
        if ((source_allowed is not None and source_type not in source_allowed) or
                (target_allowed is not None and target_type not in target_allowed)):
            findings.append(_finding("INVALID_RELATIONSHIP_ENDPOINT_TYPE", f"relationships/{rid}", f"Endpoint types {source_type} -> {target_type} violate {rel['type']} constraints."))

        constraints = definition.get("constraints", {})
        if constraints.get("sameModelEndpoints") and (resolved[0][0] != resolved[1][0] or resolved[0][0] != model_id):
            findings.append(_finding("CROSS_MODEL_COMPOSITION_NOT_SUPPORTED", f"relationships/{rid}", "This Relationship Type requires both endpoints to belong to its defining Model."))
            continue
        pairs = constraints.get("allowedTypePairs")
        if pairs is not None and not any(p.get("whole") == source_type and p.get("part") == target_type for p in pairs):
            findings.append(_finding("INVALID_COMPOSITION_TYPE_PAIR", f"relationships/{rid}", f"Composition type pair {source_type} -> {target_type} is not allowed by the Metamodel."))
        if constraints.get("singleCompositeOwner") and resolved[0][0] == model_id and resolved[1][0] == model_id:
            source_id, target_id = resolved[0][1], resolved[1][1]
            if target_id in owners and owners[target_id] != source_id:
                findings.append(_finding("MULTIPLE_COMPOSITE_OWNERS", f"relationships/{rid}", f"Element {target_id} has multiple Composite Owners."))
            owners[target_id] = source_id
        if constraints.get("acyclic") and resolved[0][0] == model_id and resolved[1][0] == model_id:
            graph[resolved[0][1]].append(resolved[1][1])

    if graph:
        color = {}
        for start in list(graph):
            if color.get(start, 0):
                continue
            stack, path = [(start, 0)], []
            while stack:
                node, index = stack[-1]
                if color.get(node, 0) == 0:
                    color[node] = 1
                    path.append(node)
                children = graph.get(node, [])
                if index < len(children):
                    child = children[index]
                    stack[-1] = (node, index + 1)
                    if color.get(child, 0) == 1:
                        cycle = path[path.index(child):] + [child]
                        findings.append(_finding("COMPOSITION_CYCLE", "relationships", "Composition cycle: " + " -> ".join(cycle)))
                        stack.clear()
                        break
                    if color.get(child, 0) == 0:
                        stack.append((child, 0))
                else:
                    color[node] = 2
                    path.pop()
                    stack.pop()
    return findings
