# F01 — Media and Stream Characteristics

**Status:** Proposed v1  
**Primary purpose:** Establish the technical identity, stream inventory, signal parameters, and native timing model of the media before other facets are analysed.

## 1. Capture targets

### Container and asset
- container/format identification and detected brands;
- file size, duration, start time, metadata tags, creation fields if present;
- stream count, stream indices, IDs, dispositions, language, title, default/forced flags;
- attachments, chapters, data streams, sidecar references where available.

### Video stream
- codec, codec profile/level, codec tag;
- coded width/height and decoded display width/height;
- pixel format, bit depth, chroma subsampling;
- sample aspect ratio and display aspect ratio;
- declared/average/r_frame_rate fields as reported (preserve labels; do not conflate);
- time base, start PTS, duration, frame count if reliably known;
- field order/interlace indicators, progressive/interlaced evidence;
- rotation/display matrix, crop metadata;
- colour range, primaries, transfer characteristics, matrix coefficients;
- HDR metadata such as mastering display/content-light metadata where present.

### Audio stream
- codec/profile, sample format, bit depth where exposed;
- sample rate, channel count, channel layout;
- time base, start PTS, duration, bitrate;
- language/disposition and stream mapping.

### Timed text and data
- codec/format, language, time base, start/duration;
- cue/packet timing where parseable;
- distinction between embedded timed text and visible burned-in text.

## 2. Method

1. Compute and record an asset hash before analysis.
2. Probe the container and all streams using a versioned tool (e.g. FFprobe).
3. Preserve complete machine-readable probe output and command/configuration.
4. Decode representative frames/audio packets when metadata needs validation.
5. For duration, frame count, and rate, retain the raw reported fields and document how any derived value was calculated.
6. If fields conflict, record each source and mark the property conflicting or uncertain rather than selecting a preferred value silently.

## 3. Timing requirements

- Store integer PTS and rational time base (numerator/denominator).
- Preserve stream start time and offset.
- Do not assume constant frame rate from nominal or average frame rate.
- For VFR media, use per-frame presentation timestamps from demux/decode.
- Preserve DTS separately when available; presentation order is not decode order.
- Frame index is an ordinal in the decoded presentation sequence, not a substitute for PTS.
- Audio timing should preserve sample index and sample rate alongside packet timestamps.
- Record discontinuities and mapping between stream clocks.

Derived seconds may be represented as:
`seconds = PTS × time_base_num / time_base_den`
but retain the source PTS and rational time base.

## 4. Colour and image signal interpretation

Record signal metadata before computing colour or luminance statistics. Do not assume Rec. 709, full range, SDR, or square pixels when the stream does not establish them. If metadata is absent or invalid, label the interpretation assumption and keep raw code-value measurements separate from display-referred estimates.

Relevant standards include ITU-R BT.709, BT.2020, and BT.2100. Their applicability depends on signal type; do not choose one solely from resolution or file extension.

## 5. Evidence

Required:
- original asset hash and size;
- full probe output;
- tool name/version and exact command/options;
- stream inventory;
- any decoded validation frames or sample excerpts;
- conflict/missing-field log;
- any proxy/derivative lineage.

## 6. Limitations

Container metadata can be absent, stale, malformed, or inconsistent with decoded essence. A reported frame rate may not describe actual presentation intervals. A codec/profile label does not prove perceptual quality. HDR metadata may be missing even when content has HDR-like appearance, and appearance alone does not prove signal encoding.

## 7. Verification

- Re-run probe with the recorded tool/version and compare stable fields.
- Check that stream indices map to the correct media streams.
- Confirm selected timestamps against decoded frames.
- Check PTS monotonicity or document valid discontinuities/reordering.
- Verify derivative lineage by hashes and transformation records.
