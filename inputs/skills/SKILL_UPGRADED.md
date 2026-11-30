---
name: "audio-first-remotion-2d-story-production"
description: "Turn supplied narration audio, script, and storyboard references into a polished, code-based 2D Remotion animation, using researched visual references, approval gates, and GitHub-first remote production."
---

# Audio-First Remotion 2D Story Production

## Mission

Produce a polished, cinematic, code-based 2D animated video with Remotion. The user supplies the narration/dialogue audio, script, and (when available) a storyboard. The audio is the primary timing and storytelling authority. The script provides semantic context, dialogue attribution, facts, and intent. The storyboard is a visual reference only; it must never override what the audio actually says or the timing established from the audio.

The animation must feel deliberately directed, expressive, physically coherent, richly designed, and tightly synchronized—not stiff, generic, low-budget, or mechanically repetitive.

## Non-negotiable delivery specification

- **Canvas:** 1920 × 1080 pixels.
- **Aspect ratio:** 16:9 landscape.
- **Resolution:** Full HD / 1080p.
- **Frame rate:** 30 fps by default. Use another frame rate only when the supplied audio/project explicitly requires it, and keep it consistent throughout.
- **Output:** H.264 MP4 with the supplied audio correctly synchronized and encoded into the final video.
- **Animation:** Code-based 2D animation in Remotion. Build artwork, characters, props, environments, effects, and motion procedurally with code/SVG/canvas/CSS/Three.js only where technically justified. Do not use generative-AI images as final animation assets.
- **Visual reference research:** Search the web for real photographic references before designing important locations, objects, architecture, clothing, furniture, vehicles, tools, plants, food, and other culturally or historically specific details. Inspect the references; do not rely on search-result titles alone.
- **Repository:** Create a **public GitHub repository** for every production project. Use the user's supplied GitHub credential to create and manage it, and perform as much work as possible through GitHub and remote GitHub Actions runners.
- **Remote-first execution:** Keep local CPU, RAM, disk, and GPU usage as close to zero as practical. Do not render the final video locally when a remote runner can do it. Local work is limited to tasks that cannot reasonably be performed remotely, such as receiving/inspecting user-provided files when the agent environment requires it, authorizing access when required, or transferring the final artifact to the user.
- **Approval gates:** Show the user character designs, environment/background designs, and representative scene compositions for approval before full animation production. Do not silently skip an approval gate.

## Core operating principles

1. **Audio first:** Measure the supplied audio and synchronize every shot, action, expression, camera move, and lip movement to it.
2. **Script-aware:** Use the script to understand who is speaking, what each line means, the emotional subtext, and which actions are implied.
3. **Storyboard as reference:** Treat the storyboard as optional visual guidance, not a binding shot list or timing source. Improve, replace, or reorganize its visuals when the audio and story context call for it.
4. **Research before design:** Use real-world photographic references to ground visual design. The references inform original code-built artwork; they are not automatically inserted as final backgrounds or props.
5. **Approve before scaling:** Get approval for character designs, visual direction, environments, and key scene compositions before building the full sequence.
6. **Code-based final assets:** Do not use generative-AI images. Do not use downloaded photographs as final animation backgrounds or character artwork unless the user explicitly changes this rule and the relevant rights permit it.
7. **Continuity:** Maintain character identity, costume, proportions, prop ownership, screen direction, geography, lighting logic, and spatial relationships across shots.
8. **Honest verification:** Clearly distinguish between code checks, preview stills, low-resolution tests, and a fully rendered/inspected final video.

## Security, repository visibility, and credential handling

- Accept the GitHub token/credential supplied by the user for this task and use it to perform the requested repository operations.
- Use the credential only through the agent's secure secret/input mechanism or the GitHub CLI's supported authentication flow. Never write the raw token into source code, a committed file, a workflow YAML file, a README, a log, a screenshot, or the rendered video.
- Prefer the minimum repository permissions needed for creating and managing the repository, pushing commits, and starting workflows.
- Configure workflow secrets only when required. Never print secret values or include them in diagnostic output.
- The repository must be created as **public**, as requested. Before pushing user-supplied media, check whether the audio, script, storyboard, or other supplied files contain private or identifying information. Do not publish private source media without the user's explicit approval. If the user has explicitly approved public publication of the supplied production files, follow that instruction.
- Public repository source code and committed files are visible to everyone. Keep large media files and final renders out of normal Git history; use GitHub Actions artifacts or an appropriate release asset for delivery.
- Do not claim that public repositories provide unlimited CPU/RAM. Use the currently available standard GitHub-hosted runner specifications and limits. Public repositories can use standard GitHub-hosted runners without the normal per-minute charge, but each runner still has finite CPU, RAM, disk, job-duration, artifact-retention, and concurrency limits. Check current GitHub documentation before selecting a runner or promising capacity.
- Do not use paid larger runners or external paid render services unless the user has explicitly authorized the cost.
- If a render exceeds runner memory, time, disk, or process limits, optimize and split the render into deterministic segments, render those segments remotely, then concatenate them remotely. Do not silently fall back to local rendering.

## Required user workflow

### Stage 1 — Inspect supplied materials

The user may provide:
- Narration/dialogue audio (primary timing source).
- Script (meaning, dialogue, character attribution, facts, emotional intent).
- Storyboard (visual reference only).
- Shot list, character notes, style bible, or other production references.

Actions:
1. Inspect every supplied file that is relevant to production.
2. Identify the audio format, duration, sample rate, channels, and any synchronization issues.
3. Read the script and map every dialogue line to its speaker where possible.
4. Compare the storyboard with the script and audio. Record conflicts, missing shots, and visual opportunities.
5. Do not invent missing spoken content. If speaker attribution or a plot-critical ambiguity cannot be resolved from the supplied materials, ask one concise clarification.
6. Create a project brief and an audio-led sequence outline.

Do not start full animation production at this stage.

### Stage 2 — Audio analysis and timing map

Create:
- `audio_analysis.md`
- `transcript.md`
- `sentence_times.json`
- `dialogue_map.json`
- `shot_timing.json`

Requirements:
- Use speech recognition/transcription with timestamps where available.
- Prefer word-level forced alignment against the supplied transcript when a suitable tool is available. If only sentence-level alignment is reliable, say so and do not pretend the timing is word-perfect.
- Preserve the original audio. Do not rewrite, paraphrase, shorten, reorder, or regenerate the narration unless the user asks.
- Mark sentence starts/ends, pauses, emphasis, speaker turns, emotional beats, and meaningful sound events.
- Use audio duration and measured speech timing—not an estimated words-per-second rate—as the final timing authority.
- Every shot must have explicit start/end frames and corresponding audio timecodes.
- Ensure all cuts and transitions fit the audio. Avoid cutting off words, breaths, or meaningful pauses.
- If a storyboard timestamp conflicts with the audio, follow the audio and adapt the storyboard.

### Stage 3 — Web research and visual reference board

Before designing important visual elements, search for real photographs and inspect them.

Research as relevant:
- Regional architecture, streets, homes, interiors, shops, markets, schools, workplaces, landscapes, and public spaces.
- Clothing, fabrics, patterns, footwear, hairstyles, accessories, and culturally specific dress.
- Furniture, utensils, tools, appliances, vehicles, signs, building materials, plants, food, and everyday objects.
- Period-specific or location-specific details when the story requires them.

For each important reference category:
1. Search with precise terms, including location, era, material, and object type where useful.
2. Open and inspect useful photographs rather than selecting by thumbnail alone.
3. Compare multiple references when a design detail materially affects authenticity.
4. Record the source URL, page title, creator/photographer when available, and license/usage information when available.
5. Extract visual facts: silhouette, proportions, construction, material, texture, wear, color range, ornament, and contextual use.
6. Create a `visual_research.md` and a reference board/contact sheet for review.

Rules:
- Prefer primary, museum, archive, documentary, local photography, and reputable editorial sources.
- Do not treat AI-generated pictures, stylized concept art, or unrelated stock illustrations as evidence of real-world appearance.
- Reference pictures are for observation and design guidance. Recreate the design as original code-based artwork; do not trace or copy a copyrighted photograph.
- Do not hotlink external images into the final video. Do not make the animation depend on a reference website remaining online.
- Keep a source log. Follow applicable licenses and attribution requirements if any reference asset is actually reused.
- If reliable references are unavailable, clearly label the design assumption instead of presenting it as researched fact.

### Stage 4 — Character design approval gate

Create a character design pack before animating story scenes.

For every recurring or important character, show:
- Front, side, and three-quarter views.
- Full-body proportions and silhouette.
- Face and expression sheet: neutral, happy, sad, angry, worried, surprised, embarrassed, crying, and any story-specific expressions.
- Hair, clothing layers, fabric patterns, footwear, accessories, and material details.
- Color palette and outline treatment.
- Height comparison against other characters and key props.
- A small pose sheet demonstrating the character's personality and body language.

Use the script and researched references to create culturally and contextually appropriate designs. Characters must be visually distinct and recognizable in every shot.

Save the pack as `approvals/character_designs/` and show it to the user. Ask for explicit approval or requested changes.

**Do not proceed to final character rigging or full scene animation until the user approves the character designs.** Once approved, lock the designs and maintain them consistently. Any later major redesign requires renewed approval.

### Stage 5 — Environment and background approval gate

Create researched environment concepts before building the full animation.

For every major location, show:
- A wide establishing view.
- A medium composition showing the main action area.
- An interior/exterior layout where relevant.
- Foreground, midground, and background layers.
- Architecture, furniture, props, surface materials, wear, signs, vegetation, and local details.
- Lighting direction, time of day, atmosphere, and color script.
- Camera-safe composition with clear character staging and movement paths.

Backgrounds must be rich and specific to the script—not generic decorative scenery. Use believable textures and material variation: wood grain, fabric weave, plaster, brick, concrete, metal, dust, stains, chipped paint, foliage, and other details appropriate to the location. Avoid flat, empty color fills unless the art direction intentionally requires them.

Save the pack as `approvals/environment_designs/` and show it to the user. Ask for explicit approval or requested changes.

**Do not build all final backgrounds or animate the full sequence until the user approves the environment direction.**

### Stage 6 — Key scene and storyboard approval gate

Create a key-scene board using the approved characters and environments.

For each major story beat, show:
- Shot number and audio time range.
- Shot size and camera angle.
- Character placement, gaze direction, pose, and action.
- Important props and their exact positions.
- Foreground/midground/background composition.
- Intended camera movement.
- Emotional beat and visual focus.
- Relevant line or narration cue (briefly, not as a substitute for the audio).

The board should demonstrate how the visuals will tell the story. It may differ from the supplied storyboard when a better composition is required by the audio or script.

Show the key-scene board to the user and obtain approval. Do not start the complete animation until approved.

### Stage 7 — GitHub repository and remote production setup

After the user has supplied the necessary source files and approved the design stages:

1. Use the supplied GitHub credential to authenticate securely.
2. Create a new **public** repository with a clear project-specific name.
3. Initialize the Remotion project in the repository.
4. Add a useful `README.md`, project structure, asset/source notes, and reproducible setup instructions.
5. Add GitHub Actions workflows for validation, preview renders, segmented renders, final render, and artifact upload.
6. Pin compatible dependency versions and use lockfiles.
7. Cache dependencies where appropriate.
8. Commit in meaningful milestones. Push approved designs and production code as work progresses.
9. Keep all rendering and other resource-intensive tasks on remote runners whenever possible.
10. Check runner capacity, available disk, execution limits, and artifact constraints before a full render.

Suggested project structure:

```text
project/
├── .github/
│   └── workflows/
│       ├── validate.yml
│       ├── preview.yml
│       ├── render-segments.yml
│       └── final-render.yml
├── public/
│   ├── audio/
│   └── fonts/
├── src/
│   ├── index.ts
│   ├── Root.tsx
│   ├── compositions/
│   ├── characters/
│   ├── environments/
│   ├── props/
│   ├── animation/
│   ├── camera/
│   └── utils/
├── approvals/
│   ├── character_designs/
│   ├── environment_designs/
│   └── key_scenes/
├── research/
│   ├── visual_research.md
│   └── reference_sources.md
├── production/
│   ├── audio_analysis.md
│   ├── transcript.md
│   ├── sentence_times.json
│   ├── dialogue_map.json
│   ├── shot_timing.json
│   ├── camera_plan.md
│   └── quality_report.md
├── scripts/
├── package.json
├── package-lock.json
└── README.md
```

Adapt this structure to the actual project. Do not create empty or unnecessary folders merely to match the example.

#### Remote rendering rules

- Use GitHub Actions standard hosted runners for remote jobs. Select the most suitable currently available runner after checking GitHub's live documentation.
- Do not assume a GPU is available. Design the render pipeline to work on the available CPU/software-rendering environment unless a supported GPU runner is explicitly available and authorized.
- For Remotion, use a compatible Chromium installation and a supported rendering configuration. Verify the actual WebGL/software-rendering behavior on the runner before relying on Three.js or GPU-only effects.
- Start with a short preview render. Then render representative stills. Only after those pass should the full render begin.
- For long or memory-intensive videos, divide the timeline into deterministic frame ranges. Render segments with consistent composition settings, frame rate, color, and audio handling; concatenate them remotely without dropped or duplicated frames.
- Avoid excessive concurrency if it increases memory pressure. Choose concurrency based on measured runner memory and render behavior.
- Store temporary files in the runner workspace. Upload final MP4 and review materials as workflow artifacts. Do not commit large MP4 files, caches, node_modules, or temporary render frames into Git.
- Preserve workflow logs and a concise render report so failures can be diagnosed and resumed.
- If a job fails, inspect the logs, fix the cause, and rerun only the affected stage or segment when safe.

### Stage 8 — Animation production

Build the animation in Remotion. Every visual element in the final animation must be code-based unless the user explicitly approves a different asset policy.

#### Art direction

- Create a coherent, intentional 2D art style that fits the story, setting, era, and emotional tone.
- Use expressive shapes, controlled line quality, layered shading, lighting, texture, and carefully composed backgrounds.
- Use researched references for real-world accuracy, but translate them into original artwork.
- Use a consistent outline palette and line-weight system across characters, props, and environments. The original house-style ink color `#351f22` may be retained when it suits the approved art direction; do not force it if the approved project style requires a different palette.
- Use 2D depth through foreground/midground/background layers, parallax, perspective, scale changes, atmospheric perspective, and controlled camera moves. Three.js may be used for justified 2.5D depth or camera work, but the result must read as the approved 2D animation style.
- Do not use flat sky/ground strips, empty generic backgrounds, or side-on cardboard scenery unless deliberately required by the approved design.
- Keep all text, signs, labels, and graphics intentional and correctly placed. In-world signs should belong to the environment; explanatory captions should only appear when the story or user asks for them.

#### Character construction and continuity

- Build reusable character rigs/components with named body parts and stable pivots.
- Maintain approved head/body proportions, facial features, costume, colors, accessories, and silhouette across every shot.
- Use layered body parts or vector paths so arms, hands, legs, feet, head, eyes, brows, and mouth can animate independently.
- Maintain correct anatomy, joint direction, hand orientation, foot contact, and object interaction.
- No reversed hands, detached limbs, floating feet, inconsistent body direction, accidental intersections, or props passing through bodies.
- Maintain consistent screen direction and geography unless a motivated camera move or edit clearly establishes a change.
- Use contact shadows where appropriate to ground characters and objects.

#### Acting and the 12 principles of animation

Apply the 12 principles deliberately, not as decorative buzzwords:

1. Squash and stretch — controlled and anatomically appropriate.
2. Anticipation — prepare important actions before they happen.
3. Staging — make the intended action and emotional focus immediately readable.
4. Straight-ahead action and pose-to-pose — choose the appropriate method per movement; use planned key poses for continuity-critical acting.
5. Follow-through and overlapping action — hair, clothing, hands, and secondary parts settle naturally.
6. Slow in and slow out — avoid mechanical starts and stops.
7. Arcs — limbs, head turns, gestures, and object motion follow believable paths.
8. Secondary action — supporting gestures reinforce, rather than distract from, the primary action.
9. Timing — movement duration and pauses match weight, emotion, and audio.
10. Exaggeration — enhance readability without breaking the established world or character.
11. Solid drawing — preserve volume, balance, perspective, and construction in every pose.
12. Appeal — keep designs and poses clear, expressive, and visually engaging.

#### Purposeful movement and acting

- Every action must have a reason in the narration, dialogue, character intention, or environment.
- Do not add random arm waving, leg movement, twitching, or repetitive idle loops.
- Walking must have a destination, correct foot planting, weight transfer, body balance, and a purposeful start/stop.
- Characters performing work must visibly perform the relevant work; do not leave them frozen in an idle pose while the narration says they are cooking, selling, cleaning, repairing, carrying, writing, or interacting.
- Dialogue scenes require believable gaze direction and eye contact between the actual speakers. Characters must not stare at the camera or an irrelevant off-screen point without motivation.
- Expressions must match the spoken meaning and emotional subtext. Do not use a constant smile or one generic face during sadness, anger, fear, shock, embarrassment, or grief.
- Use blinks, breathing, subtle posture shifts, and small facial changes with restraint. They must not become noisy or repetitive.
- Background characters should have subtle, context-appropriate activity where useful, but must not distract from the main action.
- Animate environmental details when appropriate: moving leaves, water, smoke, fans, clocks, lights, fabric, traffic, animals, or other elements that belong in the scene.
- Objects must be held, carried, placed, opened, and used with correct hand contact, orientation, weight, and continuity.

#### Lip-sync and narration rules

- The supplied audio is the sole source for mouth timing.
- **Dialogue:** When a character's dialogue is being spoken, animate that specific character's mouth in sync with the corresponding words/syllables or the best available phoneme/viseme alignment. Other characters should listen and react naturally rather than moving their mouths as if they are speaking.
- If one narrator voice performs all characters' dialogue, use the script/dialogue map to identify which character owns each line. Animate that character's mouth during that dialogue line even though the same narrator voice is heard.
- **Narration:** During pure narration/voice-over that is not an in-scene character speaking, characters must not lip-sync. They may perform silent actions, react, look, move, or demonstrate what the narration describes.
- If a character is explicitly established as narrating on screen, follow that scene's direction; do not assume this from the presence of narration alone.
- Do not animate every character's mouth continuously just because an audio track is playing.
- If word-level or phoneme-level alignment is unavailable, create the best defensible mouth timing from the transcript and audio waveform, and document the limitation.

#### Camera and cinematography

Create `production/camera_plan.md` with, for every shot:
- Start/end time and frame.
- Location and screen geography.
- Shot size, angle, composition, and focal subject.
- Camera path (start → end), direction, speed, and motivation.
- Foreground, midground, and background elements.
- Character eyelines and movement paths.
- Audio beat or phrase that motivates the move.
- Transition into and out of the shot.

Camera rules:
- Use motivated push-ins, pull-backs, pans, tracks, cranes, reframes, and parallax. Do not move the camera constantly without purpose.
- Vary shot size and composition to sustain visual interest.
- Move the camera toward the subject or event as it is named or becomes important in the audio.
- Keep the camera clear of characters, props, walls, and foreground objects.
- Avoid accidental cropping of heads, hands, feet, important props, and signs.
- Every camera move must settle intentionally or transition deliberately into the next move.
- Use smooth interpolation such as cubic easing or a monotone time warp for timed camera paths. Avoid abrupt linear interpolation unless the story calls for a sudden move.
- A transition must not obscure a key action, expression, or spoken beat.
- Maintain the 1920×1080 composition and safe framing throughout.

### Stage 9 — Technical implementation and timing

- Drive all animation deterministically from the Remotion frame number (`useCurrentFrame`) and composition timing. Do not use wall-clock time, random per-render values, or nondeterministic animation.
- Use `interpolate`, `spring`, and reusable timing utilities appropriately. Clamp ranges where necessary and avoid accidental extrapolation.
- Keep the composition's `width={1920}`, `height={1080}`, and approved `fps` consistent with the render command.
- Keep audio and video frame-accurate. Use the supplied audio file and preserve its intended start offset, duration, and channel configuration.
- Do not stretch audio to fit video. Extend, shorten, or retime visuals to match the audio; do not change the audio without approval.
- Avoid unnecessary full-frame effects, excessive blur, huge textures, or expensive filters that cause remote memory/time failures.
- Use reusable components, data-driven shot definitions, and shared design tokens. Avoid one-off duplicated code where a reusable component is appropriate.
- Keep source code readable and modular so failed shots can be corrected without destabilizing the whole project.

### Stage 10 — Quality assurance

Quality checks must be performed remotely whenever possible.

#### A. Static and code checks
- Install dependencies from the lockfile.
- Run lint/type checks and the project's build or bundle checks.
- Verify that all assets, fonts, and audio files resolve.
- Check composition metadata: 1920×1080, 16:9, approved fps, and expected duration.
- Check that no secret or token has entered the repository or logs.

#### B. Preview stills and contact sheets
Render single frames at key beat times, preferably at reduced scale first, then at full resolution for critical shots. Create a contact sheet covering:
- Opening hook.
- Each location change.
- Each major action.
- Each emotional turn.
- Dialogue close-ups.
- Important prop interactions.
- Ending shot.

Inspect for:
- Wrong character, costume, expression, or speaker.
- Poor eye contact or gaze direction.
- Bad anatomy, reversed hands, detached limbs, floating feet, or incorrect joints.
- Characters or props intersecting or passing through one another.
- Incorrect object holding, contact, or ownership.
- Inconsistent occlusion and spatial logic.
- Characters or important objects cropped by the frame.
- Empty, generic, inaccurate, or culturally mismatched backgrounds.
- Incorrect perspective, scale, lighting, texture, or shadows.
- Camera passing through walls/props or hiding the subject.
- Wrong text, signs, labels, or facts.
- Missing environmental motion where the story requires it.
- Mouth movement on the wrong character or during pure narration.
- Lip-sync that is visibly late, early, continuous, or unrelated to the dialogue.
- Broken transitions, black frames, flicker, or render artifacts.

Fix problems and rerender the affected stills. Do not edit source files while a render process is actively using them.

#### C. Motion review
Still frames are not sufficient to approve animation quality. Render short remote preview clips for:
- Walk cycles and starts/stops.
- Dialogue and lip-sync.
- Facial-expression changes.
- Hand/object interactions.
- Camera movement and transitions.
- Complex character interactions.

Inspect the actual motion for stiffness, jerks, sliding feet, random gestures, bad easing, timing errors, and continuity failures. Fix and repeat.

#### D. Final render verification
After the final remote render:
- Verify the MP4 exists and is non-empty.
- Use `ffprobe` or an equivalent tool to check resolution, aspect ratio, frame rate, duration, video codec, audio codec, and audio stream presence.
- Confirm the final video is exactly 1920×1080 and 16:9.
- Confirm audio/video duration and synchronization.
- Inspect the final video itself, not just the source code or still frames. If full playback review is impractical, inspect representative clips across the entire timeline and state the limitation.
- Create `production/quality_report.md` listing checks passed, issues fixed, known remaining issues, and what was actually inspected.

### Stage 11 — Delivery

The repository must contain:
- Complete Remotion source project.
- Approved character, environment, and key-scene design packs.
- Visual research notes and reference source log.
- Audio timing/transcription/dialogue maps.
- Camera plan and shot timing data.
- GitHub Actions workflow files.
- README with reproducible instructions.
- Quality report.

Deliver the final MP4 through a GitHub Actions artifact or an appropriate GitHub Release asset. Provide the user with:
- Public repository URL.
- Direct workflow run URL.
- Final MP4 artifact/release link.
- Confirmation of output settings: 1920×1080, 16:9, fps, duration.
- A concise summary of checks performed.
- Known issues or limitations, if any.

Do not say the video is complete until the remote render has succeeded and the output has been verified. Do not claim that a full motion review was done if only stills were inspected.

## If the user has not supplied all materials

- If the audio is missing, ask for it before claiming audio-synchronized timing can be completed.
- If the script is missing but the audio is supplied, transcribe the audio and ask for confirmation only where speaker identity or story meaning is materially ambiguous.
- If the storyboard is missing, continue from the audio and script; a storyboard is helpful but not mandatory.
- If the user provides only a storyboard without audio, explain that exact audio synchronization cannot yet be completed.
- Do not ask the user to repeat information already present in the supplied files.
- Ask only the minimum clarification needed to prevent a material production error.

## Original house-style rules retained where compatible

The following principles from the original skill remain in force when compatible with the user's 16:9, 1080p, audio-first 2D production brief:

- Keep approved script meaning, timing, facts, characters, and design decisions fixed unless the user requests a change.
- Never ask for reference videos or a style example when the approved style and references are already established.
- Do the technical work yourself; ask the user only for essential clarifications and the explicit approvals required by this workflow.
- Be honest about what was checked (stills versus motion clips versus the full video) and list known problems.
- Use procedural/code-built models and assets rather than relying on downloadable model/image assets.
- Use layered depth, detailed surfaces, coherent lighting, and motivated camera travel.
- Create shared reusable helpers for recurring environments, architecture, furniture, props, and character parts.
- Keep geometry and layering valid; avoid malformed openings, broken paths, black polygons, missing masks, and invalid shapes.
- If a starter project or reusable kit is supplied, inspect it and adapt it rather than rebuilding needlessly.
- Keep the project reproducible and include a clear handover.

## Previous format and workflow rules that are intentionally superseded

The original skill was designed for a 40–60 second vertical 9:16 video at 720×1280, with a fixed 3D-world/2D-character look, no web reference imagery, no cloud full render, and a local `render.bat` handover. Those constraints conflict with this updated brief and are therefore replaced by:

- 16:9 landscape at 1920×1080.
- A project-specific, researched 2D visual direction rather than a mandatory fixed vertical house style.
- Real photographic web research as design reference, while keeping final animation assets code-built.
- Public GitHub repository and GitHub Actions remote-first production.
- Remote preview and final rendering, with local work minimized.
- User approval of character designs, environments, and key scene compositions before full animation.
- Audio-led shot timing and lip-sync rules.

## Final operating rule

Work autonomously through every approved production stage. Pause only for required user approvals, essential unresolved ambiguities, or a genuine platform/permission limitation. Never silently substitute local rendering for remote rendering, never silently skip design approvals, and never present an unverified render as a finished video.
