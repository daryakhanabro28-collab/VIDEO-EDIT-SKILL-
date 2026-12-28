# Sound Design & Mastering Specifications

All values are **recommended starting settings** aligned with YouTube's `-14 LUFS` / `-1.0 dBTP` loudness delivery envelope.

## 1. Dialogue Processing Chain (`DX` Bus — Mono Center)
1. **High-Pass Filter**: `80–100 Hz` (`12–18 dB/oct`)
2. **Subtractive EQ**: `-1.5` to `-3 dB` at `250–400 Hz` (`Q 1.5–2.5`)
3. **Noise Reduction**: Light spectral denoise (`6–10 dB` max) only if needed
4. **Compression**: `3:1–4:1`, attack `10–20 ms`, release `80–150 ms`, `3–6 dB` GR
5. **Presence EQ**: `+1.5` to `+3 dB` at `3–5 kHz`; optional `+1–2 dB` air shelf at `10–12 kHz`
6. **De-Esser**: Split-band `5.5–8 kHz`, `2–5 dB` reduction
7. **Reverb**: `0%` dry for primary dialogue/narration
8. **Level**: Peaks `-6` to `-3 dBFS`; dialogue-gated `~ -15` to `-14 LUFS`

## 2. Background Music Energy Map (`MX` Bus — Stereo)
| Window | Energy / Style | BPM Range | Level Under Speech |
|---|---|---|---|
| `0:00–0:30` (Hook) | Immediate rhythmic pulse / tension | `105–130 BPM` | `-22` to `-26 dBFS` |
| `0:30–1:00` (Setup/Rules) | Clean plucky / drums stripped | `80–100 BPM` | `-22` to `-28 dBFS` |
| `1:00–3:00` (Progression) | Mid-high driving momentum | `105–125 BPM` | `-22` to `-26 dBFS` |
| `3:00–6:00` (Escalation) | Cue switch every `45–90 s` | `105–130 BPM` | `-22` to `-26 dBFS` |
| `6:00+` (Climax/Payoff) | High stakes → `0.3–1.0 s` silence → hit | `125–145 BPM` | `-14` to `-18 dBFS` (gaps) |

- **Ducking fades**: Attack `0.2–0.5 s`, Release `0.4–0.8 s`.
- **Crossfades**: `0.3–1.0 s` for continuous shifts; hard cut + reverb tail before big reveals.

## 3. Layered SFX Combos (`SFX` & `AMB` Buses)
- **Scene Transition**: Low wind body (`200–600 Hz`) + fast airy whoosh (`1–6 kHz`) + subtle click transient peaked on the exact cut frame (`±1 frame`).
- **Big Reveal**: `2.0–3.5 s` rising swell → `0.3–0.8 s` total music mute → sub-bass drop (`120→35 Hz`) + mid punch + shimmer tail.
- **UI / Graphic Pop**: Dry `1.5–4 kHz` pop with `±2–4` semitone variation across repeats.
- **Flash Cut**: `~10-frame` flash + camera shutter on frame 1.
- **Countdown**: Tightening pulse/tick (`-18` to `-24 dBFS`) → hard stop + sub hit at `0`.
- **Ambience (`AMB`)**: Continuous subtle room tone / setting bed at `-28` to `-38 dBFS`, HPF at `80 Hz`.

## 4. Mastering Targets
- **Integrated Loudness**: `-14 LUFS`
- **True Peak Ceiling**: `-1.0 dBTP`
- **Master High-Pass**: `30–35 Hz`
- **Delivery Format**: `AAC`, `48 kHz`, `192–320 kbps` stereo
- **QC**: Verify mono fold-down (no phase cancellation) and phone-speaker intelligibility (`300 Hz–4 kHz`).
