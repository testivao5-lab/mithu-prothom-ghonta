# GitHub backup manifest

Date: 2026-11-30. Current stage: initial publishable-source backup.

## Remote verification

**Initial source backup VERIFIED.** Commit [`486453e6af711c33d33ab512484bebb6e52aafa0`](https://github.com/testivao5-lab/mithu-prothom-ghonta/commit/486453e6af711c33d33ab512484bebb6e52aafa0) and all 43 initial tracked file blobs matched the GitHub API recursive tree. Repository visibility confirmed public.

**Original audio backup VERIFIED.** Release: https://github.com/testivao5-lab/mithu-prothom-ghonta/releases/tag/source-audio . Asset: https://github.com/testivao5-lab/mithu-prothom-ghonta/releases/download/source-audio/original-audio.zip . Public anonymous download succeeded; ZIP size/SHA-256 and original WAV exact filename, size and SHA-256 all matched. See `production/backup_verification.json`. This verification concerns source backup, not audio listening, ASR accuracy or a completed animation.

The status/manifest update containing this record is a subsequent milestone; its remote tree is checked after push. Inventory SHA-256 values describe the current local source set; use Git commit/blob checks for publication verification.

## Supplied input storage

- Original script and storyboard: `inputs/`, exact original filenames, byte hashes in `production/backup_inventory.json`.
- All supplied skill revisions: `inputs/skills/`, filenames preserved. Latest: `SKILL_FINAL_GITHUB_AUTOMATION.md`.
- Original WAV: verified release `source-audio`, asset `original-audio.zip` (ZIP_STORED; unchanged WAV with exact original filename inside). Metadata: `production/source_audio_archive.json`. No audio is in ordinary Git history.
- Authentication troubleshooting screenshot `image-1.png`: deliberately excluded; not a production asset and not approved for public publication.
- Prompt credentials / CLI credential store / auth process logs: NEVER included.

## Generated materials

Research notes/source URL manifest/rights observations, project brief/plan, original source analysis, signal QA, unaligned timing scaffolds, rejected local-ASR diagnostics, scripts, inactive workflow template, Remotion infrastructure-only skeleton and npm lockfile are in Git history. No approved artwork exists yet. All rejected ASR is marked diagnostic failure, not a transcript of actual speech.

Third-party reference photographs and photo-containing contact sheets/HTML are excluded because public redistribution rights were not established. Recreate cache only from source URLs for permitted private review; final assets must be original code artwork. `research/visual_research.md` lists private local review files that are intentionally absent here.

Actions artifacts/final render/release MP4: NOT CREATED. Workflow template outside `.github/workflows` cannot execute. No design gate has passed.

## Inventory

Exact per-file size and SHA-256 are in `production/backup_inventory.json`. The inventory excludes itself and this manifest to avoid recursive hashing. Remote tree verification must cover all committed paths, including these two files.

## Storage limits checked

Official GitHub documentation checked 2026-11-30: ordinary Git files over 100 MiB are blocked; files over 50 MiB warn. Release assets must each be under 2 GiB. The original WAV is 42,575,564 bytes, but a Release is deliberately used to keep media out of Git history, not to evade limits.

- https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github
- https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases


## Research milestone 02 additions

`research/TEA_STALL_RESEARCH.md` and `research/tea_stall_sources.json` document the 12-photo review (9 useful operational references, 3 comparison/reject), exact bilingual search order, creators, source URLs, photograph byte checksums, per-image supported detail and limitations. Only metadata and observations are published. The private photo HTML/cache/contact sheets are intentionally excluded, including CC/GFDL photos (no redistribution at this milestone). The research notes cannot be treated as approval or proof of full category/location/cast coverage. Remote commit/file-tree verification is performed after this push.
