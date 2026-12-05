# F11–F12 — Music, Voice, and Sound-Event Capture

**Status:** Proposed v1 methodology; automated analysis with human review  
**Purpose:** Capture music, speech delivery, sound effects and their audiovisual relationships using established audio-analysis and annotation practices.

## 1. Separate soundtrack layers

Capture distinct layers when separable or reliably annotatable: music, speech/dialogue/voice-over, sound effects, ambience/room tone/environmental sound, silence/near-silence and mixed/unknown sources. If stems/project data exist, treat them as declared source evidence. In a final mix, source separation is an estimate and must retain ambiguity.

## 2. Music selection and structure

Use appropriate Music Information Retrieval methods for onset/beat locations, tempo and changes, meter where supported, beat strength/rhythmic density, spectral/timbral descriptors, pitch/chroma/key where relevant, structural segmentation, music entry/exit/fades/breaks/drops/returns and dynamics.

MIREX defines community MIR evaluation tasks, including beat tracking. mir_eval supplies task-specific metrics. Essentia documents audio descriptors and algorithms. These methods do not guarantee a unique beat, mood or structure for every excerpt.

For each music layer/segment record interval, stream/stem, continuity confidence, event type, measured loudness/dynamics, relevant rhythm/spectral descriptors, beat/onset series, structural label where supported, relationships to speech/effects/visual events, evidence and uncertainty.

## 3. Mood and affect

Mood, energy, tension, warmth and urgency are interpretive labels. Use a declared vocabulary with definitions, anchors, inclusion/exclusion criteria and reviewer instructions. Allow multiple dimensions and mixed/ambiguous labels. Preserve independent ratings and disagreement.

Do not infer artist, track identity, licensing status or composer from acoustic resemblance. Model emotion output is not objective ground truth.

## 4. Sound effects and audiovisual linkage

Use hierarchical sound-event vocabularies where possible. Google AudioSet is prior art for a curated sound-event ontology and human-labelled intervals, but it is not exhaustive for editorial sound design.

For each audible event record class/ontology version, interval/boundary uncertainty, audible characteristics, source attribution as known/estimated/unknown, overlap, method, detector score, reviewer decision and evidence.

Link sound and picture with typed relations: temporal coincidence, synchronization to visible action, apparent causal correspondence, semantic accompaniment or contrast/counterpoint. Inspect event onset/offset and context. Coincidence does not prove the sound was designed for an action. Source stems/project data may establish stronger provenance.

## 5. Voice and speech delivery

### Linguistic layer
Capture speech regions, turns/overlaps, transcript and word timing, language/code-switching where supported, dialogue acts when required, disfluencies, pauses and non-speech vocalizations under a declared policy.

### Acoustic/prosodic layer
Capture speaking rate with a defined unit/window, articulation rate excluding declared pauses, pause duration/location, F0 contour/range where trackable, intensity contour, syllable/word duration, prominence candidates, voice activity and turn boundaries.

Use documented acoustic analysis such as Praat where appropriate. Record algorithm, pitch floor/ceiling, voicing threshold, window/hop size and preprocessing. Use ToBI-style prosodic annotation only with trained annotators and language-appropriate conventions; do not apply English intonational labels indiscriminately across languages.

### Paralinguistic interpretation
Tone, confidence, sarcasm, excitement, calmness or anger are not directly measured by F0 or intensity. Use a declared label scheme, context window, annotator training and independent agreement assessment. Avoid personality or psychological conclusions.

## 6. Global energy/dynamics profile

Represent synchronized channels separately: programme/short-term loudness, music beat/onset density and dynamics, speech activity/prosodic prominence, sound-effect density/transient strength, visual motion, cut/transition rate and semantic salience where annotated.

A composite energy curve requires declared normalization, weights, missing-channel policy, smoothing and validation against human judgements. Preserve component series. Loudness is not narrative intensity; motion is not emotional energy.

## 7. Sampling and evidence

Music/speech often require continuous analysis; sparse sampling misses pauses, transients, phrase boundaries and short entries. Preserve waveform/spectrogram excerpts, event timelines, scores, transcripts, beat/onset series, parameters and corrections. Inspect short/boundary-critical events at native audio timebase.

## 8. Validation

Beat/onset tracking: compare against human-annotated reference events with task-specific MIR metrics and tolerance. Speech: evaluate segmentation/transcription boundaries and word errors separately; preserve overlap/diarization uncertainty. Sound events: use class-wise precision/recall and event metrics on representative annotated material. Prosody: compare measured contours separately from human labels. Mood/tone: use independent ratings and suitable agreement. A/V relation: validate relation labels separately from temporal coincidence.

## 9. Methodological basis and limits

This combines MIR task/evaluation methodology (MIREX, mir_eval), documented audio feature analysis (Essentia), hierarchical sound-event ontology and human annotation (AudioSet), acoustic phonetic analysis (Praat) and controlled semantic annotation. No single tool or taxonomy establishes the meaning or intention of a complete soundtrack.
