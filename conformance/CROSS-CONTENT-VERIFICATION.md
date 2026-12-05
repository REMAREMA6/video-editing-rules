# Cross-Content Verification and Discrepancy Diagnosis

**Status:** Proposed v1 methodology  
**Purpose:** Decide whether a new output satisfies captured constraints when content differs, and diagnose why a passing result can still look unlike the reference.

## 1. Define the comparison question

Do not ask for one undifferentiated similarity score. Declare dimensions:
- technical signal/quality;
- temporal structure and pacing;
- semantic content and narrative roles;
- composition and subject geometry;
- motion trajectories;
- colour/image appearance;
- typography and graphic system;
- music/audio mix and sound events;
- cross-modal timing/relations;
- overall human perceptual impression.

Some dimensions require same-content correspondence. Others permit role- or structure-level comparison. The profile states which.

## 2. Alignment hierarchy

Use the strongest valid alignment:
1. exact source correspondence;
2. event correspondence;
3. semantic-role correspondence;
4. structural sequence correspondence;
5. global normalized progress for coarse description only.

Record alignment method, anchor pairs, unmatched intervals, insertions/deletions, local warping and uncertainty. Dynamic Time Warping (DTW; see Sakoe and Chiba, 1978, R39) can align suitable unequal-length feature sequences only after feature representation, distance function and allowed warping constraints are defined. It cannot establish semantic equivalence between unrelated events.

## 3. Property-specific distance and tolerance

For every property define value representation/units, distance function, coordinate/time normalization, aggregation window, acceptable tolerance, uncertainty propagation, missing-data rule and not-comparable conditions.

Metric families may include boundary precision/recall with tolerance, interval intersection-over-union, geometry distance, distribution distance, trajectory error, beat/onset alignment, text edit distance plus timing/geometry, colour difference in a declared space, and controlled subjective ratings. Select only metrics whose assumptions match the property.

A threshold must come from an applicable standard/recommendation, task-specific benchmark, documented production requirement or validated empirical calibration. Do not invent a threshold at comparison time.

## 4. Technical quality is not editorial similarity

Reference-based metrics such as VMAF, SSIM (Wang et al., 2004, R40) and PSNR address signal-quality comparisons under specific alignment and viewing/model assumptions. They do not establish story, shot order, music, motion design, graphics or editing-style equivalence. Netflix VMAF documentation states model/viewing assumptions and limitations across resolution and content domains.

Use ITU-R BT.500 for controlled subjective assessment of television image quality where applicable. Use the current ITU-T P.910 edition for subjective video, audio and audiovisual quality in multimedia applications; check the current edition and protocol. These are not universal editing-style scores.

## 5. Gated multi-criteria decision

Do not average all dimensions and allow optional strengths to hide mandatory failure.

Report:
- mandatory gates whose failure blocks acceptance;
- soft/graded criteria;
- required-property coverage;
- comparability of alignment and measurement conditions;
- uncertainty;
- required human assessment.

Outcomes:
- pass: all mandatory constraints pass and coverage is adequate;
- fail: at least one comparable mandatory constraint fails;
- partial: some required constraints pass but coverage is incomplete;
- blocked: required input/dependency is missing;
- not_comparable: required correspondence or compatible measurement is absent;
- inconclusive: uncertainty spans pass and fail regions;
- pass_with_advisories: mandatory gates pass but non-critical differences remain.

Never convert unknown, missing or not-comparable into pass.

## 6. Uncertainty-aware decisions

Pass only when the measured result and its uncertainty satisfy the acceptance region. Fail only when the result is demonstrably outside it. Return inconclusive when uncertainty overlaps the decision boundary.

For human ratings, preserve individual ratings, conditions, stimulus selection and aggregation. For automated metrics, preserve per-frame/per-window series as well as aggregates. A mean can hide localized severe deviations.

## 7. Different-content comparison

When literal content differs, compare only meaningful dimensions: role-level sequence/order, shot-scale and duration distributions, event density/temporal energy, relative composition/safe areas, graphic/typographic system, audio-to-event relationships, transitions and motion grammar. Do not compare identity-specific content if replacement is permitted; do not relax content-specific constraints when preservation is required.

## 8. Residual diagnosis when everything passes but it still looks different

Treat this as a model-coverage problem:
1. verify asset identity, display conditions, alignment, coordinate transforms, colour management, audio playback and metric versions;
2. collect independent perceptual judgements and ask reviewers to localize the interval/region and dimension;
3. map residual differences to unmatched events, intervals, regions, audio moments or cross-modal relations;
4. check whether compact AI summaries omitted details present in the canonical artifact;
5. inspect missing properties, insufficient facets, wrong unitization or absent relations;
6. check whether tolerances are too broad or calibrated on the wrong population;
7. define a candidate property/constraint and link it to residual evidence;
8. validate on held-out assets and negative cases;
9. version the change and preserve prior results under their original specification revision.

A perceptual difference is evidence that evaluation may be incomplete, not proof of which property caused it.

## 9. Human assessment protocol

Declare target population and viewing/listening context; select representative stimuli with documented sampling; randomize order where appropriate; standardize display, playback, loudness and viewing conditions; train reviewers on rating scales; collect dimension-specific ratings and localized comments; assess reviewer consistency/disagreement; report protocol and deviations.

Use the relevant ITU recommendation for the intended quality question, not a protocol outside its scope.

## 10. Methodological basis

This combines multi-criteria requirements verification, sequence alignment, objective signal metrics, controlled subjective assessment and residual/error analysis. No universal metric decides whether two different videos look the same across semantic, aesthetic and technical dimensions.
