# SDM Serialization Contract v0.1

**Status:** Working Draft

YAML is intended for authoring; JSON is an equivalent exchange representation. `sdmVersion` identifies serialization contract version; `model.version` identifies Model version; Metamodel dependency versions identify Type definitions. Do not conflate them.

A Model contains `id`, `version`, `primaryType`, `metamodels`, optional `references`, `scope`, `elements`, and `relationships`. Elements contain `id`, `type`, optional `name`, optional `properties`. Relationships contain `id`, `type`, `source`, `target`, optional `properties`.

Local endpoints may be Element ID strings. External endpoints use `{modelId, elementId}` and require a declared Model reference. Each declaration in `references.models` MUST contain `modelId` and `version`. A pinned version is serialized as `{mode: pinned, value: "1.0"}`; a floating reference is serialized as `{mode: floating}` and requires a repository-level version resolution policy. A processor without that policy MUST report the reference as unresolved/incomplete rather than silently selecting a version.

JSON Schema validates structural shape only. Semantic validation is required for uniqueness, type resolution, references, endpoint constraints, Composition ownership, and acyclicity.

See `schemas/sdm-model.schema.json` and examples. Its `$id` is the provisional project URN `urn:sdm:specification:0.1:schema:model`; changing the identifier policy is a release-level decision.
