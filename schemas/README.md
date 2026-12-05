# Machine-Readable Schemas

**Status:** Proposed v1 JSON Schema contracts; not yet accepted as a stable production release.

## 1. Schema files

- [Capture artifact schema](capture-artifact.schema.json) — manifest, assets, streams, reusable scenarios, executions, observations, evidence, inferences, constraints, semantic event graph, coverage and validation.
- [Constraint schema](constraint.schema.json) — standalone reusable constraint record.

Both use JSON Schema Draft 2020-12 and declare schema version 1.0.0. The version is independent of the repository branch/commit. A capture must pin both schema version and specification revision.

## 2. Synthetic examples

- [Synthetic capture artifact](../examples/SYNTHETIC-CAPTURE.json) — exercises the capture schema, including a scenario and semantic event graph.
- [Synthetic standalone constraint](../examples/SYNTHETIC-CONSTRAINT.json) — exercises the standalone constraint schema.

Both examples use invented placeholder values and are not observations from real media. They pass repository-side structural checks, but full Draft 2020-12 meta-validation and broader conformance tests remain outstanding.

## 2. Conceptual dependencies

The schemas implement the logical requirements in [Capture and Constraint Data Contracts](CAPTURE-AND-CONSTRAINT-DATA.md) and the shared [Observation Model](../specification/OBSERVATION-MODEL.md). The conceptual model remains authoritative for semantics; the schema validates structure, not truth.

## 3. Required contract properties

- explicit schema identifier and version;
- stable property IDs and definitions;
- typed values and units;
- native timestamp/timebase fields;
- source and derived values kept separate;
- explicit nullable/unknown states;
- evidence references and integrity hashes;
- extensibility without redefining core fields;
- compatibility and migration policy;
- validation and negative tests.

## 4. Automated checks

Run `python tools/validate_repository.py` after installing `jsonschema==4.23.0`. The script performs Draft 2020-12 meta-validation, validates both synthetic JSON examples, checks local Markdown links, and checks the continuity/uniqueness of property, reference and question registries. The GitHub Actions workflow runs the same checks on pushes and pull requests.

## 5. Validation before acceptance

Before these schemas become accepted:
1. run a JSON Schema Draft 2020-12 validator against both schema files;
2. validate full capture artifacts produced by each required facet;
3. test missing, unknown, partial, conflicting and not-applicable values;
4. test multiple streams, VFR timing, concurrency, spatial selectors and source/derived provenance;
5. test constraints with different scopes, criticality, tolerances and conflicts;
6. verify forward-compatible extension handling and migration behavior;
7. retain validation results against the exact schema commit.

No schema is accepted merely because it parses as JSON. JSON Schema cannot establish annotation truth, alignment correctness, inference validity or empirical threshold validity.
