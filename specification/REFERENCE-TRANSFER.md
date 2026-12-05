# Reference-to-New-Footage Transfer Method

**Status:** Proposed v1 methodology  
**Purpose:** Define how captured constraints are checked against new footage with different content, duration, assets or aspect ratio.

## 1. Separate reference requirements from source availability

A reference capture describes the rendered reference. A new production may provide raw footage, selected takes, stills, screen recordings, graphics, dialogue/music/effects stems, scripts, transcripts, briefs, shot lists, project data or only a flattened render. Record which inputs exist and their provenance. A constraint requiring paired source cannot be verified from a flattened render alone.

## 2. Input-readiness contract

Establish asset manifest, hashes/roles, stream inventory, technical properties, source lineage, duration/coverage, language/transcript availability, required entities/assets, rights/access limits, and missing/corrupt/duplicate/ambiguous inputs. Each dependency receives available, partial, missing, unverified, not_required or blocked. Never silently substitute a missing dependency.

## 3. Match by function and correspondence, not timestamp alone

1. Declare the matching objective: same source, same semantic event, same narrative function, same visual role, same audio cue or structural position.
2. Extract relevant descriptors: transcript/topic, entities/actions, material class, segment role, temporal context, composition, audio events and neighboring events.
3. Generate candidate correspondences using the dimensions relevant to the objective.
4. Score dimensions separately: semantic similarity, visual identity, source identity, role similarity and temporal proximity.
5. Apply sequence constraints for order, reordering, repetition, insertion, deletion and overlap.
6. Human-review ambiguous matches when they affect a critical constraint.
7. Record unmatched items; an unmatched event may be an intentional content substitution.

Dynamic Time Warping is an established sequence-alignment method for sequences of different lengths. It may be used on suitable feature sequences after correspondence and distance functions are defined. Do not blindly warp unrelated semantic content; warping can force misleading alignment.

## 4. Different topic or source content

Compare at an explicitly selected abstraction:
- content identity: same person/object/claim, only if required;
- semantic role: presenter, explanation, evidence, reaction, demonstration, transition;
- narrative function: introduction, context, claim, support, contrast, consequence, summary, call to action;
- editorial structure: ordering, duration profile, shot-scale changes, visual/audio handoffs;
- presentation grammar: composition, typography, overlays, colour, motion and sound relationships.

A content-specific constraint must not be relaxed to role-level comparison without authorization.

## 5. Different duration

Maintain absolute media time in native PTS/timebase and normalized progress coordinate, such as elapsed presentation time divided by total presentation duration. Normalized progress supports coarse structural comparison but does not establish event correspondence.

Prefer event/role alignment. Permit insertion, deletion, expansion, compression and unmatched regions. Report local and global alignment separately. Never stretch all intervals proportionally by default; this hides pacing differences and distorts dialogue, music, action and transitions.

## 6. Missing assets or content

Determine whether the item is a hard dependency or optional reference; check permitted substitution; record substitute identity and equivalence rationale. If no permitted substitute exists, mark the constraint blocked or unverifiable. Missing required input is not a pass and not necessarily a property failure.

## 7. Separate camera-recorded properties from editorial transformations

With paired source/output:
1. establish asset identity and correspondence;
2. align source/output time and space;
3. compare crop, scale, speed, colour, overlays, stabilization and other visible transformations;
4. attribute differences to editing only when correspondence supports it;
5. retain alternatives such as camera movement, lens, lighting, stabilization, sensor readout and decode transformations.

Without paired source footage, capture only rendered output. Do not claim that camera motion was added in post, a zoom is digital, a colour look was applied in an editor, or a specific production operation occurred.

## 8. Portrait/landscape and reframing

Record coded and displayed geometry separately. For cross-aspect comparison:
- map each video into its own display-normalized coordinate space;
- retain source pixel coordinates and aspect ratio;
- measure subject/region boxes, occupancy, centroid and crop loss;
- measure title/graphic safe-region placement relative to display bounds;
- declare whether each constraint is absolute-pixel, normalized-frame, subject-relative or semantic;
- compare focal-subject visibility and spatial relationships;
- identify letterbox/pillarbox, crop, pan-and-scan, reframing or layout change as visible outcomes, not hidden operations.

Do not assume portrait adaptation preserves landscape pixel positions. Some constraints require aspect-specific variants or subject-relative invariants.

## 9. Transfer outcomes

Each constraint is assigned applicable_and_testable, applicable_but_input_blocked, adapted_with_authorized_mapping, not_applicable, not_comparable or unresolved_match. Record mapping, correspondence, evidence, authorization and uncertainty. No implicit adaptation is allowed.

## 10. Methodological basis

This combines asset/metadata management, semantic annotation, sequence alignment, temporal reasoning, source/output correspondence and requirements traceability. OpenTimelineIO is relevant for explicit editorial timelines when source project data exists; a flattened render does not expose that structure. W3C Media Fragments and Web Annotation provide models for locating time/spatial portions and attaching annotations.
