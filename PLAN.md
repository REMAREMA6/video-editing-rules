# Repository Plan

**Mission:** Provide the specification and methodology reference an agent consults to understand how to capture video properties from finished audiovisual media.

## 1. Completion definition

The repository is operationally complete for its declared v1 scope when an independent capture agent can, without inventing its own conventions:

1. determine the capture scope and required facets;
2. inspect the media container and all relevant streams;
3. preserve a reliable timeline and coordinate system;
4. select and execute facet-appropriate methods;
5. retain raw evidence, tool provenance, parameters, and input identity;
6. record atomic observations with explicit units and uncertainty;
7. distinguish direct observation, inference, declarations, and unknowns;
8. derive reusable constraints only when the evidence supports them;
9. validate the capture against its declared scope;
10. produce a separate per-video artifact that can be audited and used by another agent.

Completion is bounded by the v1 facet inventory. It does not mean every possible property of every audiovisual work has been standardized.

## 2. Workstreams

### A. Mission and terminology
- Keep the repository description and README centered on the slogan.
- Maintain a strict boundary between capture specifications and video-specific captures.
- Define observation, inference, rule/constraint, evidence, and verification.

### B. Research
- Prefer primary standards bodies and official technical specifications.
- Record exact edition, current status, source access level, relevance, and limitations.
- Separate normative standards from informative guidance, research papers, and software documentation.
- Never imply that an inaccessible standard clause was reviewed.

### C. Shared capture model
- Define asset identity, streams, timeline, scenario, execution, observation, evidence, inference, constraint, and validation result.
- Define time, frame, coordinate, and unit conventions.
- Define provenance, uncertainty, coverage, and status vocabularies.

### D. Facet methodologies
- Technical media and stream properties.
- Temporal structure, shot boundaries, transitions, and pacing.
- Composition, framing, subject/object geometry, and motion.
- Colour and image appearance.
- Text, captions, and graphic overlays.
- Audio signal, loudness, events, and synchronization.
- Temporal effects, layering, compositing, and visible effect outcomes.
- Perceptual quality and cross-output verification.

### E. Validation and schema
- Define completeness and conformance checks before finalizing machine schemas.
- Keep source observations and derived values distinct.
- Use versioned schemas and explicit migration policy.
- Ensure examples are synthetic and clearly non-normative.

## 3. Current baseline delivered\n\nThe repository now contains the mission README, agent consultation guide, capture protocol, shared observation model, glossary, facet catalogue, facet methodology documents for the v1 inventory, standards review and source register, a separate capture-artifact checklist, conformance guidance, and a synthetic example. These documents form a proposed v1 framework; they do not claim every method is fully benchmarked or every facet universally automatable.\n\n## 4. Acceptance criteria

- [ ] README states the mission and slogan plainly.
- [ ] Repository is explicitly not a per-video capture database or video-generation manual.
- [ ] Capture protocol defines the full agent workflow and decision points.
- [ ] Shared model defines all core entities and provenance relationships.
- [ ] Every facet has scope, properties, method, units, sampling, evidence, limitations, uncertainty, and verification.
- [ ] Every cited standard or tool is accurately scoped and its source status recorded.
- [ ] Direct observation is separated from inference and production-cause claims.
- [ ] Timing preserves PTS/time base and handles variable-frame-rate sources.
- [ ] Validation includes negative, missing, ambiguous, and conflicting cases.
- [ ] Machine-readable schema status is explicit and does not outrun conceptual research.
- [ ] All links and repository navigation are checked.
- [ ] A new capture agent can follow the documents without needing undocumented assumptions.

## 5. Versioning policy

- **Draft:** concept or method still under investigation.
- **Proposed:** complete method contract exists but needs empirical review.
- **Accepted:** method, evidence, limits, and validation requirements are documented and reviewed.
- **Deprecated:** retained for traceability but should not be used for new captures.

Every capture artifact must record the repository specification revision or commit it followed. A future change to a measurement definition must not silently reinterpret old captures.

## 6. Research honesty

This repository cannot declare an algorithm universally reliable merely because it is published or widely used. For every method, document the task it addresses, the input assumptions, the outputs, known failure modes, and how a capture execution validates or flags its result.

Where a property cannot be reliably inferred from rendered output, specify the required additional evidence or return an explicit unknown/unavailable status.
