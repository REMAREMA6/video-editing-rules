# Machine-Readable Schemas

**Status:** Conceptual schema policy — no frozen production schema yet.

## Why schemas are not frozen prematurely

A machine-readable schema is downstream of the conceptual model and facet contracts. Freezing it before property definitions, timing semantics, evidence requirements, and uncertainty are reviewed would encode unstable assumptions into every capture artifact.

## Required schema families

When promoted from draft, schemas should cover:
- capture manifest and specification revision;
- asset and stream inventory;
- timeline and coordinate systems;
- scenario definitions and executions;
- observations and typed values;
- evidence artifacts and provenance;
- inferences and rules/constraints;
- validation and comparison reports.

## Schema requirements

- explicit schema identifier and version;
- stable property IDs and definitions;
- typed values and units;
- native timestamp/timebase fields;
- source and derived values kept separate;
- nullable/unknown states represented explicitly;
- extensible metadata without redefining core fields;
- evidence references and integrity hashes;
- compatibility and migration policy;
- validation examples and negative tests.

## Current status

The conceptual requirements are in [OBSERVATION-MODEL.md](../specification/OBSERVATION-MODEL.md) and the facet documents. No JSON Schema is declared normative until those contracts have been reviewed and a representative synthetic capture passes validation. Do not invent or assume a final JSON schema from examples.
