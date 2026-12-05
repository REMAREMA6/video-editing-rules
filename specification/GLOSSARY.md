# Glossary

**Status:** Proposed v1 terminology

| Term | Meaning |
|---|---|
| Asset | A media file or supplied evidence object, identified by hash and provenance. |
| Capture | A bounded application of the repository's methods to one or more assets. |
| Capture agent | The agent that consults the specifications and performs the inspection. |
| Capture artifact | The separate video-specific output containing observations, evidence references, and coverage. |
| Capture procedure | A documented method for inspecting or measuring a property. |
| Constraint | A scoped, evidence-backed property or relationship that can be checked on another output. It does not prescribe how to generate that output. |
| Direct observation | A measurement or detection made from the supplied media signal or metadata. |
| Evidence artifact | A retained frame, sequence, waveform, log, metadata output, annotation, or other item supporting a claim. |
| Facet | An observation domain grouping related properties and methods. |
| Inference | An interpretation derived from observations, with assumptions and alternatives documented. |
| Method | The specified algorithm, measurement procedure, parser, reviewer protocol, or combination used to obtain a result. |
| Observation | A bounded finding about a defined property, tied to an asset, stream, time/region, method, and evidence. |
| Property | A specifically defined characteristic that can be recorded, measured, or annotated. |
| Provenance | The traceable history of an input, measurement, transformation, annotation, and claim. |
| Rule | A reusable proposition derived from evidence and bounded by applicability conditions and tolerances. |
| Scenario | A reusable inspection plan describing questions, inputs, methods, sampling, and expected evidence. |
| Scenario execution | One actual run of a scenario with its inputs, toolchain, configuration, outputs, and deviations. |
| Specification revision | The exact repository version/commit governing a capture. |
| Verification | Applying compatible capture methods to a new output and comparing observations with a declared constraint. |
| Unknown | A property or cause that cannot be established from the available evidence. |

## Terminology discipline

- Use **shot** only when the segmentation definition is clear; a detector's "scene" label is not automatically an editorial shot.
- Use **transition** for an observed interval/change pattern, not as proof of a named software effect.
- Use **camera motion** only for a supported interpretation; otherwise report image/global motion.
- Use **colour** and **luminance** with a declared signal/display interpretation.
- Use **loudness**, **peak**, **RMS**, and **sample peak** according to their distinct measurement definitions.
- Use **not observed** only for inspected coverage; it does not mean absent from the entire asset.
