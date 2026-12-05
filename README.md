# Video Editing Rules — Capture Specifications

**Status:** Research draft  
**Purpose:** A specification and guidance repository for agents that inspect finished videos and capture their observable properties.

## What this repository is

This repository defines **how video properties should be investigated, captured, measured, represented, evidenced, and validated**.

It is a reference specification for a capture agent. An agent consults these documents before analysing a reference video so that its inspection is systematic, evidence-backed, and repeatable.

## What this repository is not

This repository is **not** the store of rules captured from individual videos. It does not aim to accumulate one video's measurements, shot timings, colour values, audio levels, or other per-video findings as its own specification content.

Those findings are outputs of applying the specifications to a particular video. They belong in separate capture artifacts or datasets, outside this specification repository unless a clearly labelled, non-normative example is intentionally included.

Likewise, this repository is not a video-generation workflow and does not prescribe how an editor or AI must create a video.

## Intended relationship

```text
Video Rules specification repository
  └── tells an agent HOW TO CAPTURE
        ├── what facets/properties to inspect
        ├── what evidence to collect
        ├── which measurement methods are appropriate
        ├── how to record provenance and uncertainty
        └── how to validate captured results
                    |
                    v
           Capture agent examines a reference video
                    |
                    v
          Separate per-video capture artifact
                    |
                    v
       Another agent can use selected captured rules
       as output constraints for a new video
                    |
                    v
       New video is independently measured and checked
       against the selected constraints
```

The specification repository defines the capture method and expected structure. A per-video capture is an instance produced by following that method. The two must not be conflated.

## Core design principle

**Specify the capture; do not pre-populate the specification with video-specific findings.**

For every proposed facet, the repository should establish:

1. What property or phenomenon can be observed in a rendered video?
2. What exactly should the capture agent inspect?
3. Which authoritative standards, established methods, or validated techniques support the inspection?
4. What data should be measured or recorded, and in what units/representation?
5. What evidence must be retained so another party can audit the finding?
6. What sampling, conditions, and tools are required?
7. What are the method's limitations, ambiguity, and uncertainty?
8. How should the capture agent distinguish direct observation from inference?
9. How can the captured result be verified on another video?

A facet is not accepted merely because it sounds plausible. Its capture guidance must be supported by authoritative sources or clearly labelled research evidence, and its limitations must be explicit.

## Repository contents

- `VIDEO-EDITING-FACET-SPECIFICATIONS.md` — initial research draft and candidate facet catalogue.
- `research/STANDARDS-REVIEW.md` — evaluation of authoritative standards and prior art for capture guidance.

Further directories and documents should be added as research establishes their need. The repository structure is not frozen.

## Terminology

- **Specification repository:** This repository; it defines capture requirements and guidance.
- **Capture agent:** The agent applying those requirements to inspect a video.
- **Capture procedure:** A documented method for examining a property.
- **Observation:** A finding recorded by applying a capture procedure to a specific video.
- **Capture artifact:** The separate, video-specific output containing observations and evidence references.
- **Rule/constraint:** A reusable statement derived from captured observations, with its evidence and scope preserved.
- **Verification:** Applying the relevant measurement procedure to a new output and checking it against a selected constraint.

The terms observation, rule, and constraint may be refined as the research develops. Their separation must remain.

## Research discipline

- Prefer primary standards bodies, official technical specifications, peer-reviewed research, and authoritative industry engineering publications.
- Identify exactly what each source standardizes or recommends; do not overstate its scope.
- Distinguish a standard, a measurement method, a software implementation, and an experimental technique.
- Do not convert a detector's output into ground truth without validation.
- Do not infer hidden production operations from a flattened rendered result.
- Preserve unknowns and uncertainty instead of inventing values.
- Record source links, publication/status information, relevance, limitations, and the project's treatment of each source.

## Initial status

The existing facet document is a research draft, not an approved final taxonomy or complete capture manual. Research must validate and expand it before schemas or implementation requirements are frozen.
