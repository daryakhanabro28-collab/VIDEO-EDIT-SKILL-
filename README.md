# Retention Edit & Sound Design

A standalone, **visual-style-agnostic** AI Skill (`SKILL.md`) plus tested Python/FFmpeg helper scripts for retention-first video editing, layered sound design, story-driven background music ducking, and YouTube loudness mastering (`-14 LUFS` / `-1.0 dBTP`).

Works with **16:9**, **9:16**, and **1:1** formats without imposing any external channel's branding, color palette, typography, animation style, camera style, characters, or scriptwriting voice.

## Repository Structure

```text
retention-edit-sound-design/
├── SKILL.md                          # Standalone Gemini / Antigravity skill file
├── README.md                         # Documentation & quick-start guide
├── LICENSE                           # MIT License
├── .gitignore                        # Python, OS, and media output ignores
├── references/
│   ├── editing-parameters.md         # Pacing, cuts, transitions, and FX quick reference
│   └── sound-design-specs.md         # Voice chain, music energy map, layered SFX, mastering
├── scripts/
│   ├── generate_sfx.py               # Procedural copyright-free SFX generator (FFmpeg)
│   ├── mix_and_master.py             # DX cleanup, sidechain ducking & 2-pass -14 LUFS master
│   └── apply_edit_fx.py              # Silence detection, punch-in, shake & flash cut helpers
└── templates/
    └── timeline.example.json         # Example scene/audio timeline schema
```

## Using the Skill

### Option 1: Antigravity / Gemini Skills
Place `SKILL.md` (or this whole folder) in your custom skills directory and invoke it in chat:

```text
Use retention-edit-sound-design skill for: <your topic, script, or uploaded voiceover>
```

### Option 2: Direct Upload
Attach `SKILL.md` to any compatible AI chat and ask it to follow the instructions in `SKILL.md`.

### Supported Input Modes
- **Mode A — Topic Only**: Generates an original script, storyboard, pacing plan, SFX/music map, and asset checklist.
- **Mode B — Existing Script**: Preserves your script verbatim, splits scenes, estimates timing, and builds the complete edit & sound plan.
- **Mode C — Voiceover Upload**: Anchors scene cuts, B-roll, music cues, and SFX directly to the real audio timestamps while keeping the original voice intact.

## Running the Helper Scripts

### Requirements
- Python `3.10+`
- `ffmpeg` and `ffprobe` installed and available on `PATH`

### 1. Generate Original Copyright-Free SFX
Creates layered WAV files (`48 kHz`): `sfx_whoosh.wav`, `sfx_sub_drop.wav`, `sfx_riser.wav`, and `sfx_pop.wav`.

```bash
python3 scripts/generate_sfx.py --out output/sfx
```

### 2. Clean Dialogue, Duck Music & Master (`-14 LUFS` / `-1.0 dBTP`)
Applies high-pass filtering, EQ, compression, sidechain ducking beneath speech, and two-pass EBU R128 loudness normalization.

```bash
python3 scripts/mix_and_master.py \
  --voice path/to/voiceover.wav \
  --music path/to/music_bed.wav \
  --out output/mastered_audio.m4a
```

### 3. Apply Editing Effects & Detect Dead Air
```bash
# Detect silent gaps longer than 0.25s for tight hook trimming
python3 scripts/apply_edit_fx.py silence --input clip.mp4 --noise -35dB --duration 0.25

# Hard punch-in (115% centered scale on 1920x1080)
python3 scripts/apply_edit_fx.py punch-in --input clip.mp4 --output clip_punchin.mp4 --scale 1.15 --width 1920 --height 1080

# Damped impact camera shake (first 0.30s)
python3 scripts/apply_edit_fx.py shake --input clip.mp4 --output clip_shake.mp4 --duration 0.30

# Quick ~10-frame flash cut pop (30 FPS)
python3 scripts/apply_edit_fx.py flash --input clip.mp4 --output clip_flash.mp4 --frames 10
```

## Notes
- Only use original, procedurally generated, user-owned, or properly licensed music, SFX, and footage.
- The reference documents and `SKILL.md` intentionally separate **recommended starting parameters** from project-specific creative choices.
- Default delivery target: `H.264` (`yuv420p`), `AAC` `48 kHz`, `-14 LUFS` integrated, `-1.0 dBTP` true peak, `+faststart`.

## License
MIT — see [LICENSE](LICENSE).
