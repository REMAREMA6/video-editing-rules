# F10–F11 — Audio Signal, Events, and Synchronization

**Status:** Proposed v1  
**Purpose:** Capture technical audio characteristics and time-based events without treating semantic classification as an objective signal measurement.

## F10 — Audio signal and mix characteristics

### Properties
- codec, sample format, sample rate, channel count/layout;
- channel mapping and peak per channel;
- programme integrated loudness and loudness range where applicable;
- short-term and momentary loudness time series;
- true peak;
- silence/near-silence intervals under declared threshold;
- dynamic range descriptors with exact method;
- spectral descriptors and changes;
- clipping, distortion, noise, and other audible/technical impairments where assessed.

### Procedure
1. Preserve original stream and stream-level metadata.
2. Decode using a documented path; record downmix/resampling if performed.
3. Measure the full programme using ITU-R BS.1770 edition/version for loudness and true peak where the task calls for those quantities.
4. Record channel configuration, gating, windowing, aggregation, and units.
5. Preserve per-channel values and time-varying measurements when useful; do not hide local peaks in a programme-wide average.
6. Use explicit thresholds and window lengths for silence/noise-floor detection.
7. Distinguish LUFS/LKFS, LU, dBFS, dBTP, RMS, and other quantities; they are not interchangeable.
8. EBU R 128's -23 LUFS recommendation is broadcast programme guidance, not a universal target for all internet/social video. Capture the reference; do not force a target.

## F11 — Audio events and audiovisual synchronization

### Properties
- candidate speech, music, sound-effect, ambience, and silence intervals;
- speech turns and speaker tracks where requested;
- onset/transient timestamps;
- beat candidates and tempo estimates, with method and confidence;
- event-to-cut offsets;
- audio/video synchronization offset and drift;
- lip-sync alignment where appropriate and evidence exists.

### Procedure
1. Analyse the complete audio signal or explicitly declared overlapping windows.
2. Record event classifier/model and version; labels are hypotheses until reviewed.
3. For beat/onset analysis, retain onset curve or event evidence and algorithm parameters.
4. Establish a shared timeline using stream PTS/timebase and audio sample indices.
5. Record offset sign convention and units.
6. For lip-sync, identify a visible articulatory event and corresponding acoustic event; use a method suited to speech and retain evidence. Do not infer sync from music transients.
7. SMPTE timecode or container timestamps may provide time addresses, but the capture record must still preserve stream timing and mapping.

## Limitations
Speech/music classifiers can confuse overlapping content; onset and beat trackers may lock to subdivisions or transient instruments; downmixing changes channel relationships; lossy codecs alter peaks and spectral content; timecode labels do not guarantee stream clocks are aligned. Human review may be needed for semantic categories.

## Evidence
Retain decoded audio identity, probe output, measurement logs, per-channel metrics, loudness time series, waveform/spectrogram excerpts, event scores, model versions, and reviewer decisions.

## Verification
Compare equivalent channel layouts and measurement standards. For loudness, compare the same programme measurement and gating; for local mix behaviour, align windows. For event timing, compare event definitions and timebase before calculating tolerance. A single integrated loudness match does not establish an equivalent mix.
