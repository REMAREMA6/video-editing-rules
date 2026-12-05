# Semantic Event Graph and Temporal Meaning Model

**Status:** Proposed v1 methodology  
**Purpose:** Capture what is said, shown and heard, and how those elements relate over time, without conflating media timeline with story interpretation.

## 1. Layered annotation

Keep at least these layers separate:
1. Signal: frames, samples, timed-text cues, streams and timestamps.
2. Entity: visible people/objects/places, audible speakers/sources, graphic elements and tracks.
3. Action/event: what an entity does or what audible/visual event occurs.
4. Language: transcript, words, turns, dialogue acts, speech functions and non-speech vocalizations.
5. Semantic: topics, propositions, claims, references and relations.
6. Narrative/editorial: rhetorical role, narrative beat, section function, juxtaposition and apparent emphasis.
7. Interpretation: why elements may have been combined, with evidence and alternatives.

Each layer has its own evidence class and uncertainty. Narrative interpretation never overwrites signal observations.

## 2. Semantic unitization

There is no universal moment length. Define units according to the question:
- frame/sample or instantaneous event;
- micro-event/action phase;
- word, utterance, speaker turn or dialogue act;
- shot/segment;
- scene/continuous situation;
- narrative beat/rhetorical move;
- section/chapter;
- whole programme.

Units may be nested and overlapping. State boundary rules, pause/overlap treatment and whether boundaries are points or half-open intervals. Preserve source timestamps when adding normalized narrative coordinates.

For semantic coding, define a codebook with inclusion/exclusion criteria, ambiguous cases and adjudication rules. Exploratory open coding can discover categories; accepted labels must be stabilized and tested with independent annotators.

## 3. Speech and meaning

When dialogue matters:
1. establish speech regions and speaker turns;
2. transcribe with word/segment timestamps and language identification where supported;
3. preserve disfluencies, overlaps, uncertainty and inaudible spans under a declared policy;
4. annotate dialogue acts/communicative functions using a declared scheme;
5. link utterances to visible speakers only when audiovisual evidence supports it;
6. annotate references to visible entities/events only with evidence;
7. separate transcript from paraphrase, topic, claim and rhetorical interpretation.

ISO 24617-2:2020 is relevant prior art for dialogue-act annotation. It defines semantic units, communicative functions, multidimensional dialogue annotation and DiAML representation. It is not a complete scheme for all edited video; extensions require documentation.

## 4. Visual material taxonomy

Maintain separate dimensions:
- material/source class: live-action footage, still image, screen capture, animation, generated graphic, presentation slide, document, game capture, archival/stock-like material, unknown;
- shot/framing class: scale, viewpoint, orientation and composition;
- depicted content: entity, action, location and event;
- editorial role: presenter/talking head, illustrative insert, evidence/demo, reaction, establishing context, transition/bridge, title/card, outro/call-to-action, unknown;
- source provenance: supplied asset, linked source, project reference, inferred/unknown.

"Talking head" is a visible/editorial role; it does not prove a dedicated production setup. "B-roll" is often an editorial role/convention; from a flattened render, annotate visible function and mark source provenance unknown unless independently established.

## 5. Sequence and order

Represent canonical presentation order, event order within segments, parallel audio/video/caption/graphics tracks, narrative order when different, and supported flashback/flash-forward interpretations. Record insertions, repetitions, omissions and reordered content.

Use sequence indices where useful, but do not rely on index alone. Store intervals and temporal relations such as before, meets, overlaps, during, starts, finishes and equals. W3C OWL-Time adopts Allen-style interval relations to express temporal ordering and concurrency.

## 6. Cross-modal relations

Use typed, evidence-backed relations:
- synchronized_with: temporal alignment within declared tolerance;
- depicts_or_references: semantic reference between dialogue/text and visible content;
- illustrates: content supports or explains a spoken statement;
- reacts_to: response relation supported by event sequence/context;
- contrasts_with: juxtaposition annotated under a declared scheme;
- accompanies: concurrent presence without a stronger claim;
- causally_linked: only when evidence supports causality beyond coincidence;
- unknown_relation: cannot be established.

Record source/target IDs, evidence, method/reviewer, temporal overlap, confidence and alternatives. Temporal co-occurrence alone supports accompaniment at most; it does not prove illustration, reaction or causality.

## 7. Parallel events

Represent each event as an interval or instant attached to one or more tracks/entities. Speech, music, effects, movement, titles and transitions may overlap. Preserve each event's own boundaries and relations rather than flattening activity into one primary label.

Graph nodes include entities, events, utterances, segments, assets and interpretations. Edges include temporal, spatial, semantic, referential, synchronization and editorial-role relations. Attach evidence selectors to nodes and edges.

## 8. Narrative "why"

A plausible rhetorical/narrative function may be annotated only under a declared label scheme and review policy. Record interpretation, definition, supporting events/relations, alternative readings, annotator/model/version, confidence and whether it was declared in a brief/project or inferred from the render.

Do not claim the creator's actual motive from juxtaposition alone. Prefer a qualified annotation such as "functions as an illustration under this scheme" rather than asserting authorial intention without declared evidence.

## 9. Evidence and validation

Retain frame sequences, audio intervals, transcripts, OCR/timed text, entity tracks, codebook version, relation annotations and adjudication history. Evaluate semantic labels against independent expert annotation. Report label precision/recall or suitable agreement statistics separately from temporal boundary error. Preserve disagreement.

## 10. Sources and limits

Relevant foundations include ISO 24617-2:2020 dialogue annotation; W3C OWL-Time interval relations; W3C Web Annotation selectors; Google AudioSet hierarchical sound-event ontology and human annotation; and Krippendorff content-analysis methodology. None supplies a universal ontology of video narrative or a definitive algorithm for authorial intent.
