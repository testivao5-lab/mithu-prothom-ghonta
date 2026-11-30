# মিঠু — প্রথম ঘণ্টা

Audio-first, original code-based 2D story production. **WORK IN PROGRESS — no completed animation or verified alignment.**

## Canonical project backup

This public repository is the durable source-of-truth backup for publishable production materials. The active specification is [`SKILL_FINAL_GITHUB_AUTOMATION.md`](inputs/skills/SKILL_FINAL_GITHUB_AUTOMATION.md). See [`BACKUP_MANIFEST.md`](BACKUP_MANIFEST.md) for storage, checksum and verification status and [`STATUS.md`](STATUS.md) for current limits.

Target: **1920×1080, 16:9 landscape, 30 fps, H.264 MP4**, supplied original narration synchronized and unchanged. Artwork must be original Remotion/code/SVG/CSS/canvas, not generative images or downloaded reference photos.

### Included

- Original Bengali script and storyboard under `inputs/`, with original filenames.
- Supplied skill revisions, current brief/plan, publication permissions and continuity/conflict notes.
- Audio metadata, signal-only QA, unaligned timing scaffolds and explicitly rejected local ASR diagnostics.
- Research query audit, source URLs, attribution, rights restrictions and factual observations. No third-party reference photographs.
- Remote ASR script and an **inactive** Actions workflow template.

### Audio source backup

Release `source-audio` is reserved for `original-audio.zip`. The archive retains the exact original WAV filename and unchanged bytes. The archive is separate from Git history. Its presence/download verification must be checked in the backup manifest; this README alone does not certify an upload.

Original WAV SHA-256: `e59eba178ac928c8ef67c944ea34c8cd94d6baeb60ca8c12848347c90102c42a`.
Duration: **886.99 s**, 24 kHz mono 16-bit PCM.

The user expressly approved necessary supplied script/storyboard/audio for public publication on 2026-11-30. This does not grant redistribution rights to external photographic references. Private authentication troubleshooting screenshots, credential files and process logs are excluded.

## Current execution limit

Existing GitHub CLI OAuth authentication has repository access but lacks `workflow` scope. Permission-refresh attempts failed on network connection resets. The user paused the latest device session. No fresh browser/device login is required just to make this repository backup.

The command tool available to this agent has only command-text input, not an independent environment/secret field. Therefore the user-supplied prompt token cannot be injected as a temporary environment value without placing its literal value into a command transcript. The token is not repeated, encoded into commands, written into files, or used in this backup. This is a tool-interface limitation, not a rejection of prompt-provided credentials as such.

The workflow stays at `workflow-templates/audio-analysis.yml` until authenticated workflow-write access is available. It is **not installed under `.github/workflows/` and cannot run in its current location**. No remote ASR or render run has started.

## ASR plan, not verified output

Prepared remote script: `scripts/remote_asr.py`, using CPU int8 `Systran/faster-whisper-large-v3`. First run: 60-second sample; only after review may full audio run. Script verifies source checksum and produces unverified segment/word hypotheses. Automated Bengali-script and coverage checks are sanity checks, not WER, speaker identification, forced alignment or listening review.

Standard public `ubuntu-24.04` runner live documentation was checked on 2026-11-30: 4 CPU, 16 GB RAM, 14 GB SSD. Workflow timeout is 180 minutes. No GPU/paid larger runner is assumed. https://docs.github.com/en/actions/reference/runners/github-hosted-runners

Python 3.13/direct ASR dependencies and action commits are pinned. Full transitive production lockfiles remain to be generated and verified. Static Python compilation is not a successful remote runtime test.

## Gates and reproducibility

Audio/shot timing remains UNALIGNED. Photo coverage has not reached 8–12 useful photos for each important category. Character, environment and key-scene designs are unapproved. No final rigging, scene animation, lip-sync, preview clip or final render has occurred. Early backup/infrastructure does not waive any gate.

A future Remotion skeleton may be backed up before approvals, but it must not pretend to contain finished designs/scenes or synchronized shots. Final rendering stays on remote standard runners. Rejected ASR files under `production/rejected-asr/` are diagnostic failures, **not captions or evidence of what was spoken**.

## Remotion infrastructure skeleton

`src/` registers only a single-frame technical gate slate (`InfrastructureGateOnly`), not story animation. Exact dependency versions and `package-lock.json` are backed up. `npm ci` then `npm run typecheck` are reproducible checks to run remotely once workflow access is restored; they have not been run here. `npm run check:gates` must fail while approvals/alignment remain false. There is intentionally no final render command yet. No Remotion dependencies were installed and no frame/video rendered locally during this skeleton/lockfile preparation.
