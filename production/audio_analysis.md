# Audio analysis — metadata inspection only

- Original: `Generated Audio November 30, 2026 - 12_04PM.wav`
- Size: 42,575,564 bytes.
- RIFF WAV, uncompressed PCM, mono, 24,000 Hz, 16-bit.
- Samples/channel: 21,287,760.
- Measured sample duration: **886.99 seconds (14:46.990)**.
- At 30 fps, covering all samples requires at least **26,610 video frames (887.000 seconds)**; final frame extends 10 ms beyond audio. This is a container/frame-grid calculation, not an approved edit duration. No extra ending hold is approved or added.
- Original audio was downloaded and inspected with Python's standard-library WAV reader. It was not edited, regenerated, resampled, or stretched.
- SHA-256: `e59eba178ac928c8ef67c944ea34c8cd94d6baeb60ca8c12848347c90102c42a`.

## Not yet checked

Listening review, actual voice identity/count, missing/repeated words, clipping, noise, silence boundaries, speaker turns, forced alignment, phonemes, and audio-to-script fidelity have NOT been verified. Metadata cannot establish these facts.

No ASR or forced-alignment service is available as a supplied tool. Heavy transcription must use a suitably authorized remote environment under the skill's remote-first requirement; no local model installation or rendering was performed. GitHub connector lookup returned unsupported; no authenticated GitHub CLI or GH_TOKEN/GITHUB_TOKEN was available during inspection. The chat-exposed credential was not copied into commands or used.

`transcript.md` holds the supplied script, explicitly not a verified audio transcript. `sentence_times.json` is marked NOT_ALIGNED. `dialogue_map.json` contains 37 untimed source cue groups, not a final speaker event track. `shot_timing.json` contains 105 untimed storyboard proposals, not render-ready timings. No word-perfect or frame-accurate speech alignment is claimed.


## 2026-11-30 — authorized local ASR attempt

User granted a limited local ASR exception. Base/small first-minute tests produced mixed-script/corrupted text and were rejected for alignment. Small full-duration attempt exited 137 (likely memory limit). Full audio signal-only measurements: peak -0.584 dBFS, RMS -20.217 dBFS, 0 full-scale samples; these do not establish listening quality or speech timing. See `LOCAL_ASR_REVIEW.md`, `signal_qa.json`, and `asr/validation.json`. Original WAV checksum reverified; no video render or speech-service upload. All render timing remains unaligned.
