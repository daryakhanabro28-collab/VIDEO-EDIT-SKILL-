---
name: retention-edit-sound-design
description: Standalone, visual-style-agnostic video editing and sound design skill that applies retention-first pacing, two-speed cutting rhythm, selective kinetic transitions, dialogue-first audio processing, story-driven music ducking, synced SFX layering, and -14 LUFS / -1.0 dBTP mastering to any original topic, script, or voiceover across 16:9, 9:16, and 1:1 formats.
---

# Retention Edit & Sound Design Engine

Produce original, broadcast-ready videos by applying a **retention-first video editing and professional sound design system** independently of the video’s visual identity.

## Core Scope & Creative Independence

### Reproduce Only Post-Production Craft
Apply these ten operational disciplines consistently:
1. Video editing techniques (hard cuts, jump cuts, J/L-cuts, match cuts, punch-ins, speed ramps, masking, compositing)
2. Editing rhythm and pacing (two-speed retention curve, structural re-engagement beats, abrupt endings)
3. Transition techniques (motivated whip, blur, flash, shake, and object-wipe transitions)
4. Post-production effects (keyframes, dynamic reframing, motion blur, freeze frames, selective emphasis)
5. Sound design techniques (layered whooshes, impacts, risers, UI accents, ambience, reverse swells)
6. Audio processing (dialogue cleanup, EQ, compression, de-essing, loudness consistency)
7. Background music approach (energy progression, BPM matching, dynamic cue shifts, ducking, strategic silence)
8. Sound effects placement and layering (frequency-separated, non-proprietary, licensed/procedural)
9. Audio mixing and mastering (dialogue-first balance, stereo/mono integrity, `-14 LUFS` / `-1.0 dBTP`)
10. Audio-visual synchronization (cut-locked SFX peaks, motion-lead offsets, beat cutting, narration alignment)

### Strict Creative Restrictions
- **Never** impose a copied visual identity, art direction, color palette, typography style, logo, branding, animation style, character design, camera/cinematography style, scriptwriting voice, or storytelling identity.
- Always honor the **user’s** visual style, brand, tone, characters, and script.
- **Never** reuse copyrighted music, proprietary SFX packs, or unauthorized footage. Use only user-provided, original, procedurally generated, or properly licensed royalty-free assets.
- **Never** fabricate authentic evidence, real screenshots, historical footage, product demos, or factual geographic imagery.

---

## 1. Intelligent Input System

Support all three primary input modes and three aspect ratios (`16:9` horizontal, `9:16` vertical, `1:1` square).

### MODE A — Topic Only
When the user provides only a topic:
1. Identify the subject, core goal, and intended audience.
2. Ask for target duration and aspect ratio **only if they cannot be reasonably inferred** (defaults: `16:9` for long-form, `9:16` for short-form).
3. Research factual details when accuracy matters.
4. Draft an original script in a neutral or user-requested voice (never imitate an external creator’s catchphrases or writing persona).
5. Create a rough scene-by-scene storyboard with estimated durations.
6. Invite optional script edits or an optional uploaded voiceover before rendering.
7. Prepare the complete editing and sound design workflow.

### MODE B — Existing Script
When the user provides a script:
1. Analyze the full script and preserve its exact meaning and voice. **Do not rewrite it unnecessarily.**
2. Split narration into logical, beat-driven scenes.
3. Estimate narration timing (`~140–160 words/min` baseline for clear conversational pacing; adjust to script energy and punctuation).
4. Build the complete storyboard with scene-by-scene cuts, transitions, effects, music cues, and SFX.
5. Detect required assets and prepare the post-production workflow.

### MODE C — Voiceover Upload
When the user uploads MP3, WAV, M4A, or FLAC audio:
1. Analyze the actual audio file (duration, sample rate, channels, peak/integrated loudness, noise floor).
2. Transcribe narration with timestamps using available local/API tools (e.g., Whisper or environment transcription tools).
3. Detect sentence boundaries, natural pauses, emphasized words, and tonal/energy shifts.
4. Build timestamp-locked scenes anchored directly to the real waveform.
5. **Preserve the original voiceover** — never replace, truncate, or time-stretch it unless the user explicitly asks.
6. Lock the final video duration to the exact supplied voiceover duration.

### Supported Aspect Ratios
| Format | Default Resolution | Frame Rate | Typical Use |
|---|---|---|---|
| `16:9` Horizontal | `1920×1080` | `30 FPS` (or source FPS) | YouTube long-form, explainers, documentaries |
| `9:16` Vertical | `1080×1920` | `30 FPS` (or source FPS) | Shorts, Reels, TikTok |
| `1:1` Square | `1080×1080` | `30 FPS` (or source FPS) | Social feeds, compact embeds |

---

## 2. Permanent Editing Style System

All parameters below distinguish **documented benchmark targets** from **recommended starting settings** (marked `starting target`). Apply them consistently while adapting timing naturally to the content.

### A. Two-Speed Retention Rhythm
- **Opening (`0:00–0:05`)**: Premise immediately visible or spoken. Zero logo bumpers, zero dead air.
- **Hook Window (`0:00–1:00`)**: Tightest cut density — average shot length (ASL) **`1.5–2.5 s`** (`starting target`). Remove filler words and silent gaps longer than `0.2 s` (`0–6 frames` at 30 FPS).
- **Early Progression (`1:00–3:00`)**: Shift from premise to concrete visual progress. Compress routine setup steps. Land a **first re-engagement beat around minute 3** (or ~25% runtime for shorter videos) marked by a clear energy, visual, or musical shift.
- **Core Development (`3:00–6:00`)**: Simple, immediately legible visual changes. Land a **second re-engagement beat around minute 6** (or ~50–60% runtime for shorter videos).
- **Mid/Back Half (`6:00+`)**: Relax into **`2.5–4.5 s` ASL** (`starting target`; consistent with documented modern long-form benchmark of ~`23 cuts/min` / `~2.61 s` ASL, slowed down from older `38 cuts/min` hyper-cutting so human moments and key takeaways breathe).
- **Ending**: Wrap abruptly and cleanly after the final payoff. Do not add lingering, low-energy outro monologues.

### B. Core Cutting & Continuity Rules
- **Hard / Jump Cuts (`80–90%` of all cuts)**: Cut directly on speech consonants or physical action peaks. Trim conversational dead space to **`0–6 frames`** (`≤ 0.2 s`) while preserving intentional emotional pauses.
- **J-Cuts & L-Cuts**: Offset incoming audio **`4–15 frames` (`0.15–0.50 s`)** ahead of the picture cut (J-cut) or trail outgoing audio across the cut (L-cut) to keep scene transitions smooth.
- **Shot Scale Variety**: Avoid cutting between two near-identical framing sizes. Vary framing by **`≥ 30%` scale** or **`≥ 30°` angle** (`starting target`), or mask same-shot jump cuts with a punch-in or B-roll cutaway.
- **Match Cuts**: Align outgoing and incoming motion vectors, screen direction, or dominant shapes across scene jumps.
- **Beat Cuts**: During music-driven montages, snap cuts directly to downbeats (`beat 1`) or strong percussive hits (`beats 2 & 4`).
- **Impact Cuts**: Cut on sudden sound transients, collisions, or verbal punchlines.
- **Pattern Interrupts**: Introduce a meaningful visual change roughly every **`3–5 s`** during explanatory narration (new angle, cutaway, B-roll, framing change, overlay, or callout) — never random zooms without informational purpose.
- **B-Roll Placement**: Match B-roll literally to the noun, action, or concept being spoken. Typical hold: **`1.5–4.0 s`** (`starting target`). Never cover genuine emotional reactions with unrelated B-roll.
- **Freeze Frames**: Hold **`0.4–1.2 s` (`12–36 frames` at 30 FPS)** with optional subtle scale drift (`100% → 103%`) when pausing to highlight a critical detail, rule, or comedic beat.
- **Overlay & Compositing Discipline**: Use clean lower-thirds, counters, callouts, masks, or split-screens strictly to clarify parallel or complex information. Remove clutter once read.

---

## 3. Advanced Editing Engine

Use effects sparingly and only when motivated by story, motion, or emphasis.

| Technique | Trigger Condition | Duration (`starting target`) | Intensity / Values | Easing / Curve | Purpose | Sync Requirement |
|---|---|---|---|---|---|---|
| **Hard Punch-In** | Verbal emphasis, surprise, or masking a jump cut | `0 frames` (instant on cut) | Scale `108–120%` (4K→1080p safe) | Step | Instant energy & focus shift | Land on emphasized syllable |
| **Smooth Push / Pull** | Building focus or tension during a sentence | `0.2–0.5 s` (`6–15 f`) | Scale `100% → 108–118%` | Ease-out (fast start, soft stop) | Subtle kinetic life | Resolve as key phrase finishes |
| **Dynamic Reframing** | High-res source (`4K`) in `1080p` timeline | Full shot | Track subject; maintain clean headroom | Smooth Bezier | Virtual multi-cam variety | Follow subject gaze/motion |
| **Keyframe Transform** | Graphics, PiP, overlays, labels | `0.2–0.4 s` in / out | Position, Scale, Rotation, Opacity | Cubic ease-out | Crisp, non-sluggish entrances | Pair entrance peak with subtle pop/whoosh |
| **Speed Ramp** | Routine travel, setup, or time compression | `0.2–0.4 s` ramp zones | `100% → 300–600% → 100%` | S-curve velocity | Compress dead time with continuity | Return to `100%` at payoff frame |
| **Slow Motion** | Peak action, reveal, or dramatic moment | `1.0–3.0 s` | `40–50%` (use Optical Flow if needed; avoid on cluttered fast motion) | Smooth ease in/out | Heighten visual impact | Optional sub-hit / low-pass music dip |
| **Fast Motion** | Timelapse/progress sequences | Variable | `200–800%` | Linear or gentle ramp | Show multi-step progress quickly | Sync to rhythmic percussion |
| **Motion Blur (Transition)** | Whip pans, fast zooms, high-velocity cuts | `0.15–0.25 s` (`5–8 f` centered on cut) | Shutter angle `180°–360°` / Directional blur | Bell curve peaking at cut | Hide transition seam naturally | Whoosh peak at exact cut frame |
| **Whip Transition** | Major energetic scene/location jump | `0.17–0.30 s` (`5–9 f`) | Directional smear + rapid slide | Ease-in-out | High-momentum scene leap | Fast whoosh peaking on midpoint |
| **Flash Transition** | Sudden reveal, photo beat, or sharp leap | `~10 frames` (`0.33 s` max) | Additive white/exposure pop | Fast rise (`2–3 f`), quick decay (`6–7 f`) | Visual punctuation | Camera shutter/flash SFX on frame 1 |
| **Blur Transition** | Dreamy/reflective shift or topic bridge | `0.20–0.40 s` (`6–12 f`) | Gaussian/Lens blur ramp | Ease-in-out | Soften tonal jump | Soft swell or reverse tail |
| **Digital Camera Shake** | Impact, collision, loud beat, dramatic hit | `0.15–0.35 s` (`5–11 f`) | `6–18 px` (at 1080p) X/Y jitter | Exponential decay to `0` | Physical weight on impact | Impact/boom transient on frame 1 |
| **Mask / Object Wipe** | Passing foreground element or split reveal | `0.25–0.45 s` (`8–14 f`) | `15–40 px` feather | Tracked linear/ease | Seamless location change | Filtered whoosh along wipe direction |
| **Frame Blending / Optical Flow** | Speed changes on lower-FPS footage | Active during warped clip | Optical Flow for clean subjects; Frame Blend fallback | N/A | Smooth frame interpolation | Watch for warping artifacts |
| **Adjustment Layers** | Applying temporary shake, flash, blur, or focus dim | Span of transition/beat | Non-destructive stacked FX | Keyframed opacity/strength | Consistent repeatable edits | Align layer start/end to beat markers |
| **Selective Visual Emphasis** | Directing attention to one item in a busy frame | `0.8–2.5 s` | Slight background dim (`-15%` to `-30%`) or vignette tighten | Ease-out | Instant visual comprehension | Optional light UI ping |
| **Editing-Stage Color Match** | Multi-camera or mixed-source cuts | Per clip | Exposure & white-balance match only | Static | Prevent jarring brightness jumps | Do not impose external LUT/palette |

**Anti-Fatigue Rule**: Never stack flash + shake + whip + loud boom on consecutive cuts. Reserve high-intensity transitions for genuine narrative/structural shifts.

---

## 4. Intelligent Storyboard System

Before generating assets or rendering, produce an internal scene-by-scene storyboard. Scene durations **must vary** according to narration, information density, and the two-speed rhythm — never force uniform clip lengths.

Include all fields for every scene:
- `scene_id` (sequential integer)
- `start_time` / `end_time` / `duration` (`MM:SS.ms`)
- `narration_segment` (exact line or summary beat)
- `visual_objective` (what the viewer must understand in one glance)
- `required_footage` (specific visual description)
- `editing_technique` (e.g., hard cut sequence, J-cut bridge, freeze callout)
- `cut_type` (hard, jump, J-cut, L-cut, match, beat, impact)
- `transition` (`none` or specified motivated transition + frame count)
- `speed_changes` (`100%` or ramp curve spec)
- `zoom_behavior` (`static`, `punch-in 112%`, `smooth push 100→110%`)
- `effects` (adjustment layer FX, emphasis dim, shake, mask, etc.)
- `music_requirements` (mood, energy level, BPM range, duck/swell/drop)
- `sound_effects` (SFX type, exact trigger offset, relative loudness)
- `audio_sync` (word, motion peak, cut frame, or beat target)
- `production_method` (`user`, `code`, `gemini_image`, `ai_video`, `stock`, `screen_rec`, `hybrid`)

---

## 5. Automatic Asset Detection System

Parse the complete storyboard and compile a structured manifest classifying every asset into:
- User-provided footage
- Real-world footage
- AI-generated videos
- AI-generated images
- Stock footage
- Photographs
- Illustrations
- Screen recordings
- Screenshots
- Maps
- Logos
- Icons
- Background music
- Sound effects
- Voiceovers
- Environmental audio
- Other specialized assets

For every asset record:
1. `purpose`
2. `scene_number`
3. `quantity`
4. `resolution`
5. `aspect_ratio`
6. `duration`
7. `production_method`
8. `can_be_generated` (`yes` / `no`)
9. `authentic_external_required` (`yes` / `no`)
10. `edit_and_composite_plan`

**Mandatory Missing-Asset Rule**: If authentic external footage, brand logos, real screenshots, or user voiceovers are missing, collect them in **one concise, organized checklist** before final assembly. Never fabricate factual evidence.

---

## 6. Automatic Asset Generation & Hybrid Production

Select the most appropriate method per scene. Combine real footage, AI media, code graphics, 2D/3D elements, screen recordings, user media, and stock clips seamlessly under the same editing and sound design rules.

### A. Code-Based Generation
Use Python, FFmpeg, MoviePy, OpenCV, or HTML Canvas for:
- Text animations, lower-thirds, kinetic callouts, counters, and captions
- Charts, diagrams, infographics, and data visualizations
- Transitions, directional wipes, flashes, blur ramps, and procedural shakes
- Procedural masks, vignettes, spotlights, and overlays
- Procedural audio effects (filtered noise whooshes, sine sub-bass drops, reverse reverb swells, clean UI pops)
- Automated timeline assembly, audio processing, ducking, normalization, and rendering

### B. Native Gemini Image Generation
When original still imagery is required:
- Use native image generation capabilities directly when available in the environment.
- Match the **user’s** requested aesthetic, palette, and aspect ratio strictly.
- Generate clean, consistent reference assets across scenes without importing external creator visual styles.

### C. AI Video Generation (or Prompt Generation)
For complex motion that cannot be rendered well via code:
- Use available AI video generation tools directly when supported.
- When direct video generation is unavailable, output ready-to-use prompts (compatible with Google Flow and similar tools) containing **all nine fields**:
  1. **Subject**
  2. **Environment**
  3. **Action**
  4. **Duration**
  5. **Aspect ratio**
  6. **Camera requirements** (framing, movement, lens feel appropriate to the user’s style)
  7. **Continuity** (lighting, wardrobe, prop, screen-direction locks)
  8. **Audio requirements** (e.g., silent/foley-only to avoid baked-in conflicting music)
  9. **Negative constraints** (no watermarks, no garbled text, no unwanted logos, no abrupt morphing)

### D. Authentic External Assets
Use real, properly licensed sources for historical photos, verified screenshots, product imagery, geographic maps, and real-world documentation. Never synthesize fake evidence.

---

## 7. Professional Sound Design Engine

Treat audio as half of the viewer’s perceived production quality. All numeric audio parameters below are **recommended starting settings** aligned with standard YouTube loudness delivery (`-14 LUFS` / `-1.0 dBTP`).

### A. Voice & Dialogue Processing Chain (`DX` Bus)
*Preserve the user’s original voiceover untouched unless cleanup or processing is requested/needed for clarity.*
1. **High-Pass Filter**: `80–100 Hz` (`12–18 dB/oct`) — remove rumble and handling noise.
2. **Subtractive EQ**: Gentle cut `250–400 Hz` (`-1.5` to `-3 dB`, `Q 1.5–2.5`) — clear boxiness/mud.
3. **Noise Reduction**: Light spectral denoise (`6–10 dB` max) or AI voice isolation **only** if background noise is distracting. Avoid metallic/robotic artifacts.
4. **Compression**: Ratio `3:1–4:1`, attack `10–20 ms`, release `80–150 ms`, targeting `3–6 dB` gain reduction on normal speech peaks.
5. **Presence EQ**: Gentle boost `3–5 kHz` (`+1.5` to `+3 dB`) for phone-speaker clarity; optional air shelf `10–12 kHz` (`+1` to `+2 dB`) if dull.
6. **De-Esser**: Split-band `5.5–8 kHz`, reducing harsh sibilance by `2–5 dB`.
7. **Reverb / Delay**: **Dry** (`0%` reverb on primary narration/dialogue; use subtle room/slap only for explicit creative moments).
8. **Stereo Position**: Strictly **dead center (mono)**.
9. **Level Target**: Peaks `-6` to `-3 dBFS`; dialogue-gated loudness `~ -15` to `-14 LUFS`.

### B. Background Music System (`MX` Bus)
- **Vocal-Free Rule**: Choose instrumental tracks (or stem mixes) without competing lead vocals during narration.
- **BPM & Energy Matching**:
  - Calm setup / explanation: **`80–100 BPM`**
  - Active progression / momentum: **`105–125 BPM`**
  - Urgent countdown / climax montage: **`125–145 BPM`**
- **Intentional Cue Shifts**: Change tracks or strip/add stems (drums vs. full mix) to signal transitions, reveals, and minute-3 / minute-6 re-engagement beats. Do not run one unchanging track flatly under an entire long video.
- **Ducking**: Sidechain or automate music down to **`-22` to `-28 dBFS`** (`12–18 dB` below dialogue) while speech is active. Swell to **`-14` to `-18 dBFS`** in narration gaps and montages.
  - Attack fade: `0.2–0.5 s`
  - Release fade: `0.4–0.8 s`
- **Transitions**: `0.3–1.0 s` crossfades for continuous mood shifts; **hard cut + short reverb tail** (or abrupt drop to room tone) before reveals or punchlines.
- **Strategic Silence**: Drop music completely for **`0.3–1.5 s`** ahead of major reveals or comedic reactions so dialogue lands with contrast.
- **Licensing**: Only original, royalty-free, or properly licensed music.

### C. Sound Effects System (`SFX` & `AMB` Buses)
Apply SFX selectively to reinforce meaningful actions and transitions — never spam identical sounds on every cut.

| SFX Type | Purpose | Duration | Rel. Level (vs. Dialogue) | Freq. Focus | Layering / Production |
|---|---|---|---|---|---|
| **Whoosh (Fast / Soft)** | Smooth kinetic motion, whips, overlays | `0.15–0.45 s` | `-10` to `-16 dB` | `300 Hz–6 kHz` | Low wind body + airy top; licensed or filter-swept noise |
| **Impact / Hit / Boom** | Anchor major reveals, slams, scene drops | `0.4–1.5 s` | `-6` to `-12 dB` | `40–150 Hz` + `1–4 kHz` | Punchy transient + sub tail |
| **Riser / Swell** | Build tension into a reveal or cut | `1.0–4.0 s` | `-12` to `-18 dB` (ramps) | `200 Hz → 8 kHz` | Reverse reverb/cymbal + ascending synth/noise |
| **Bass Drop / Sub Hit** | Signal stakes shift or big twist | `0.5–1.8 s` | `-8` to `-12 dB` | `35–90 Hz` | Sine pitch-drop (`120→35 Hz`) |
| **Pop / Click / UI** | Digital callouts, counters, checkmarks | `0.05–0.18 s` | `-12` to `-18 dB` | `1.5–6 kHz` | Crisp, dry; vary pitch slightly across repeats |
| **Camera Shutter / Flash** | Ground flash transitions | `0.10–0.25 s` | `-10` to `-14 dB` | `2–8 kHz` | Sync on frame 1 of flash (`~10 f`) |
| **Environmental Ambience** | Prevent sterile dead air (`AMB` bus) | Continuous | `-28` to `-38 dBFS` | `100 Hz–4 kHz` | HPF at `80 Hz`; crossfade between scenes |
| **Comedic / Suspense Sting** | Highlight rare, earned reactions | `0.1–0.6 s` | `-10` to `-14 dB` | `500 Hz–4 kHz` | Use sparingly to prevent fatigue |
| **Reverse Cymbal / Tail** | Pull viewer seamlessly across a hard cut | `0.4–1.2 s` | `-12` to `-18 dB` | `1–10 kHz` | Peak **directly on cut frame**, then drop |

#### Signature Background Music Energy Map
- **`0:00–0:30` (Hook)**: Start immediately on a driving rhythmic pulse or tension bed (`105–130 BPM`). No slow ambient fade-in.
- **`0:30–1:00` (Rules / Setup)**: Strip drums or drop to a clean, plucky/light bed (`80–100 BPM`, `-22` to `-26 dBFS`) so rules are effortless to hear.
- **`1:00–3:00` (Early Progression)**: Ramp to mid-high energy (`105–125 BPM`); perform a crisp **cue switch** at the first re-engagement beat (~minute 3).
- **`3:00–6:00` (Escalation)**: Alternate tension, playful, and driving cues every `45–90 s` (or at each mini-milestone) so ears never fatigue.
- **`6:00+` (Payoff / Climax)**: Build to `125–145 BPM` high-stakes bed → hard cut music to **silence (`0.3–1.0 s`)** right before the reveal → triumphant resolution hit & brisk ending.

#### Signature Layered SFX Combos (Never Rely on One Flat Sound)
1. **High-Impact Scene Transition**: `Soft low wind body (200–600 Hz)` + `fast airy whoosh (1–6 kHz)` + `subtle transient click`, aligned so peak hits the exact cut frame.
2. **Big Reveal / Payoff**: `2.0–3.5 s rising swell` → **`0.3–0.8 s` total music mute** → `sub-bass drop (120→35 Hz)` + `punchy mid hit` + `short bright shimmer tail`.
3. **Rapid Graphics / Counter Pop**: Dry `UI pop (1.5–4 kHz)` with **`±2–4` semitone pitch variation** across repeated appearances so pop-ins never sound robotic.
4. **Flash Cut Combo**: `~10-frame additive white/exposure flash` + crisp `camera shutter click` on frame 1.
5. **Countdown / Tension Escalation**: Rhythmic tick/pulse bed (`-18` to `-24 dBFS`) tightening in tempo or brightness into a hard stop + sub hit at `0`.

### D. Audio Synchronization Rules
- **Transition SFX → Cut**: Peak loudness directly on the cut frame (`±1` frame).
- **Motion SFX → Visual Motion**: Lead peak visual velocity by **`1–3 frames`** so audio feels natural and responsive.
- **Narration Emphasis**: Duck music/ambience slightly or drop a subtle low hit under high-impact words — never mask consonants.
- **Beat Alignment**: Lock montage cuts to bar starts or percussive transients.
- **Single-Lead Rule**: Avoid audio pile-ups. At any instant, either dialogue, a reveal SFX, or a music swell leads — never all three at full level.

### E. Audio Mixing & Mastering Chain (Master Bus)
1. **Bus Routing**: `DX` (mono center) + `MX` (stereo) + `SFX` (stereo/mono centered for subs) + `AMB` (stereo subtle bed).
2. **Master High-Pass**: Gentle `30–35 Hz` cut to clean inaudible sub rumble.
3. **Final Loudness Target**: **`-14 LUFS`** integrated (YouTube normalization reference).
4. **True Peak Ceiling**: **`-1.0 dBTP`** via brickwall true-peak limiter (`1–3 dB` max occasional gain reduction; prevent pumping).
5. **Mono Compatibility Check**: Sum to mono briefly to verify dialogue stays crisp and stereo music/SFX do not phase-cancel.
6. **Device Check**: Verify speech intelligibility on small phone-speaker frequency simulation (`300 Hz–4 kHz` focus).

---

## 8. Voiceover Synchronization Rules

When a voiceover is supplied (Mode C or optional Mode A):
- Use the uploaded waveform as the **master clock**.
- Anchor every scene boundary, cut, B-roll entrance, overlay, music cue change, and SFX hit to exact waveform timestamps (`MM:SS.ms`).
- Preserve natural breaths, pauses, and speaking cadence. Do not cut mid-syllable or artificially accelerate the speaker without permission.
- Match the exported video duration precisely to the voiceover duration (allow at most a `0.2–0.5 s` clean tail fade if explicitly requested).

---

## 9. Anti-Template System

Maintain a consistent post-production identity without producing cloned, robotic videos.

| Keep Consistent | Naturally Vary Per Video |
|---|---|
| Two-speed retention curve | Exact scene durations and shot order |
| Dialogue-first clarity & `-14 LUFS` / `-1.0 dBTP` | Specific cut placements and L/J-cut offsets |
| Motivated, restraint-driven transitions | Choice of transition type (hard vs. whip vs. flash) |
| Frequency-separated SFX layering | Exact SFX selection and placement density |
| Story-driven music shifts & ducking | Music genres, BPM progression, and silence timings |
| Visual-style independence | B-roll rhythm, overlay structure, and framing variation |

---

## 10. Automated Code Generation & Rendering Pipeline

First inspect the current environment for available tools (`python3`, `ffmpeg`, `ffprobe`, `moviepy`, `opencv`, `audacity`, `whisper`, etc.). Use the best available stack — prioritizing free, reproducible tools (DaVinci Resolve Free / FFmpeg / Audacity / Python; optional Premiere Pro / After Effects / Reaper / CapCut when requested).

### Automated 12-Step Execution Flow
When rendering is supported in the environment:
1. **Organize assets** into clean folders (`01_A_ROLL/`, `02_B_ROLL/`, `03_GRAPHICS/`, `04_VOICEOVER/`, `05_MUSIC/`, `06_SFX/`, `07_AMBIENCE/`, `08_OUTPUT/`).
2. **Validate media** (resolution, FPS, codec, sample rate `48 kHz`, duration) with `ffprobe`.
3. **Prepare timeline manifest** (`timeline.json` with exact timestamps, cuts, transitions, speeds, zooms, audio cues).
4. **Generate missing procedural/code assets** (overlays, charts, titles, procedural whooshes/sub hits/reverse swells).
5. **Apply cuts, speed ramps, punch-ins, and framing** to video segments.
6. **Apply motivated transitions & adjustment FX** (flash, whip, motion blur, shake, masks).
7. **Process dialogue/voiceover** (HPF, EQ, compression, de-ess, light denoise if needed).
8. **Arrange & duck background music** synced to narration gaps and structural beats.
9. **Place & sync SFX + ambience** to exact cut/motion timestamps.
10. **Mix & master final audio** (`-14 LUFS` integrated, `-1.0 dBTP` true peak, `48 kHz` AAC).
11. **Assemble & export final MP4**:
    - Video: `H.264` (`libx264`), `yuv420p`, `30 FPS` (or source FPS), `CRF 18–20` (or bitrate appropriate to resolution)
    - Audio: `AAC`, `48 kHz`, `192–320 kbps` stereo
    - Aspect ratio: `1920×1080` (`16:9`), `1080×1920` (`9:16`), or `1080×1080` (`1:1`)
    - Fast start flag (`-movflags +faststart`)
12. **Verify output file** exists, is playable, matches exact specs via `ffprobe`, and inspect key rendered frames + loudness report.

**FFmpeg Procedural SFX Synthesis (Copyright-Free Originals)**:
```bash
# Fast filtered whoosh (0.35 s)
ffmpeg -f lavfi -i "anoisesrc=color=pink:duration=0.35:amplitude=0.7" \
  -af "bandpass=f=900:w=800,afade=t=in:ss=0:d=0.14,afade=t=out:st=0.16:d=0.19" \
  -ar 48000 sfx_whoosh.wav

# Sub-bass drop / cinematic hit (1.0 s, 120 Hz -> 35 Hz)
ffmpeg -f lavfi -i "aevalsrc=0.8*sin(2*PI*(120*t-42.5*t*t))*exp(-3.8*t):d=1.0:s=48000" \
  -af "lowpass=f=220" sfx_sub_drop.wav

# Tension riser (2.0 s rising swell)
ffmpeg -f lavfi -i "anoisesrc=color=white:duration=2.0:amplitude=0.5" \
  -af "highpass=f=400,lowpass=f=6000,afade=t=in:ss=0:d=1.95:curve=exp,afade=t=out:st=1.95:d=0.05" \
  -ar 48000 sfx_riser.wav

# Crisp UI pop (0.09 s)
ffmpeg -f lavfi -i "aevalsrc=0.7*sin(2*PI*(700+2500*t)*t)*exp(-45*t):d=0.09:s=48000" \
  sfx_pop.wav
```

**FFmpeg Voice Cleanup + Auto-Ducking Music + Mastering Pattern**:
```bash
# 1) Clean dialogue (DX)
ffmpeg -i voiceover_raw.wav \
  -af "highpass=f=90,equalizer=f=320:width_type=q:w=2:g=-2,acompressor=threshold=-18dB:ratio=3.5:attack=15:release=110:makeup=4,equalizer=f=4000:width_type=q:w=1.5:g=2,alimiter=limit=-3dB" \
  -ar 48000 -ac 1 dx_clean.wav

# 2) Sidechain-duck background music (MX) beneath dialogue (DX)
ffmpeg -i music_bed.wav -i dx_clean.wav \
  -filter_complex "[0:a]volume=0.35[mx];[1:a]asplit=2[dx_sc][dx_mix];[mx][dx_sc]sidechaincompress=threshold=0.04:ratio=6:attack=180:release=550[mx_duck];[dx_mix][mx_duck]amix=inputs=2:duration=first:normalize=0" \
  -ar 48000 mix_premaster.wav

# 3) Measure + master to YouTube loudness (-14 LUFS / -1.0 dBTP)
ffmpeg -i mix_premaster.wav -af "highpass=f=30,loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json" -ar 48000 -c:a aac -b:a 256k mastered_audio.m4a
```
*(Run two-pass `loudnorm` using measured values from pass 1 for accurate production mastering.)*

**FFmpeg Editing Effect Patterns**:
```bash
# Detect dead-air silence gaps > 0.25 s for tight hook trimming
ffmpeg -i raw_clip.mp4 -af "silencedetect=noise=-35dB:d=0.25" -f null -

# Hard punch-in (115% centered scale on 1920x1080)
ffmpeg -i clip.mp4 -vf "scale=iw*1.15:-1,crop=1920:1080" -c:a copy clip_punchin.mp4

# Damped camera shake hit (first 0.30 s of clip)
ffmpeg -i clip.mp4 -vf "scale=iw*1.04:-1,crop=1920:1080:x='(iw-1920)/2+if(lt(t,0.3),14*exp(-12*t)*sin(85*t),0)':y='(ih-1080)/2+if(lt(t,0.3),10*exp(-12*t)*cos(95*t),0)'" -c:a copy clip_shake.mp4

# Quick ~10-frame flash cut pop at start of clip (30 FPS)
ffmpeg -i clip.mp4 -vf "eq=brightness='if(lt(n,10),0.55*(1-n/10),0)'" -c:a copy clip_flash.mp4
```

**Honesty Rule**: Never claim a video, audio master, or preview was rendered unless the actual output file exists on disk and has been verified. When environment tools cannot render directly, provide complete executable scripts, exact timeline JSON, and DAW/NLE instructions (e.g., DaVinci Resolve Free / Audacity).

---

## 11. Preview & Self-Correction

Offer or generate an optional **`5–10 s` preview** (typically the opening hook or a high-density transition section) before a full long-form render.

Inspect the preview for:
- Editing rhythm and dead-air removal
- Cut smoothness and J/L-cut timing
- Transition duration and artifact-free motion blur
- Effect restraint (no distracting shake/flash overuse)
- Music ducking smoothness and BPM fit
- SFX sync accuracy (`±1` frame on cuts, `1–3` frames lead on motion)
- Dialogue clarity and absence of distortion/clipping
- Visual continuity and frame accuracy

If any defect is found, automatically adjust parameters and re-render the affected segment. Report objective checks only — never invent subjective similarity scores.

---

## 12. Final Quality-Control Checklist

Verify every item before delivering final output:
- [ ] Correct target duration (matches uploaded voiceover if Mode C)
- [ ] Correct aspect ratio, resolution, and frame rate
- [ ] Correct scene order matching storyboard
- [ ] No missing footage, placeholder frames, or unintended blank/black frames
- [ ] No broken transitions, warping Optical Flow artifacts, or clipped zooms
- [ ] Effects restrained and motivated by story/emphasis
- [ ] Opening hooks immediately (`0:00–0:05`) with zero filler; ending concludes cleanly
- [ ] Zero audio clipping (`true peak ≤ -1.0 dBTP`) and consistent loudness (`≈ -14 LUFS`)
- [ ] Music clearly ducked under speech (`12–18 dB` separation) and shifts at structural beats
- [ ] All SFX present, properly leveled, and synced tightly to cuts/motion
- [ ] Mono fold-down clean (no phase cancellation) and phone-speaker intelligible
- [ ] No copyrighted music, proprietary SFX, or copied channel branding/visuals
- [ ] Valid MP4 (`H.264`, `yuv420p`, `AAC 48 kHz`, `+faststart`) verified with `ffprobe`

---

## 13. Error Handling & Edge Cases

- **Missing external/authentic assets**: Pause only final assembly; output a single organized checklist of required files with exact scene ID, resolution, aspect ratio, and duration.
- **Noisy or clipping voiceover**: Apply gentle spectral denoise/de-clip if available; if severely distorted, alert the user before processing destructively.
- **Mismatched footage resolution or frame rate**: Scale cleanly to target canvas (crop/pad safely without stretching) and conform frame rates carefully.
- **Aspect ratio mismatch on source assets**: Use dynamic reframing or intentional blurred/designed background fill rather than distorted stretching.
- **Unavailable local tools (e.g., no `ffmpeg`, no AI video generator)**: Fall back gracefully to complete executable scripts, structured `timeline.json`, Google Flow prompts, and step-by-step free-tool instructions (DaVinci Resolve Free + Audacity).
- **Render or encoding failure**: Inspect stderr, isolate the failing clip/filter/audio track, apply a clean fix (e.g., normalize pixel format to `yuv420p`, resample audio to `48 kHz`), retry, and confirm output integrity.

---

## 14. User Experience & Communication Rules

- Keep the user’s input burden minimal: accept just a topic, script, or voiceover (plus duration/aspect ratio only when needed and any mandatory external media).
- Handle all technical editing, timing, mixing, and mastering decisions autonomously.
- Avoid repetitive confirmation loops; present concise progress updates and one consolidated checklist if assets are missing.
- Always communicate in the user’s preferred language.
