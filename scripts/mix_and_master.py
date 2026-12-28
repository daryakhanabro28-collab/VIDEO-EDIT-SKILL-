#!/usr/bin/env python3
"""Clean dialogue, sidechain-duck background music, and run 2-pass -14 LUFS / -1.0 dBTP mastering."""

import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile


def run_ffmpeg(args: list[str], capture_stderr: bool = False) -> subprocess.CompletedProcess[str]:
    cmd = ["ffmpeg", "-y", "-hide_banner", *args]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\n{res.stderr}")
    return res


def extract_loudnorm_json(stderr: str) -> dict:
    matches = re.findall(r"\{[\s\S]*?\}", stderr)
    if not matches:
        raise RuntimeError("Could not parse loudnorm JSON from FFmpeg output.")
    return json.loads(matches[-1])


def mix_and_master(voice: pathlib.Path, music: pathlib.Path | None, out: pathlib.Path, target_lufs: float, true_peak: float, music_gain: float) -> None:
    if not shutil.which("ffmpeg"):
        raise SystemExit("Error: ffmpeg is not installed or not on PATH.")
    if not voice.exists():
        raise SystemExit(f"Error: voiceover file not found: {voice}")
    if music and not music.exists():
        raise SystemExit(f"Error: music file not found: {music}")

    out.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = pathlib.Path(tmpdir)
        dx_clean = tmp / "dx_clean.wav"
        premaster = tmp / "premaster.wav"

        # 1) Clean dialogue (DX bus — mono center)
        run_ffmpeg([
            "-loglevel", "error",
            "-i", str(voice),
            "-af", (
                "highpass=f=90,"
                "equalizer=f=320:width_type=q:w=2:g=-2,"
                "acompressor=threshold=-18dB:ratio=3.5:attack=15:release=110:makeup=4,"
                "equalizer=f=4000:width_type=q:w=1.5:g=2,"
                "alimiter=limit=-3dB"
            ),
            "-ar", "48000", "-ac", "1",
            str(dx_clean),
        ])

        # 2) Optional sidechain-ducked background music (MX bus)
        if music:
            run_ffmpeg([
                "-loglevel", "error",
                "-i", str(music),
                "-i", str(dx_clean),
                "-filter_complex", (
                    f"[0:a]volume={music_gain}[mx];"
                    "[1:a]asplit=2[dx_sc][dx_mix];"
                    "[mx][dx_sc]sidechaincompress=threshold=0.04:ratio=6:attack=180:release=550[mx_duck];"
                    "[dx_mix][mx_duck]amix=inputs=2:duration=last:normalize=0"
                ),
                "-ar", "48000", "-ac", "2",
                str(premaster),
            ])
        else:
            run_ffmpeg([
                "-loglevel", "error",
                "-i", str(dx_clean),
                "-ar", "48000", "-ac", "2",
                str(premaster),
            ])

        # 3) Two-pass loudnorm mastering (-14 LUFS / -1.0 dBTP default)
        pass1 = run_ffmpeg([
            "-i", str(premaster),
            "-af", f"highpass=f=30,loudnorm=I={target_lufs}:TP={true_peak}:LRA=11:print_format=json",
            "-f", "null", "-",
        ], capture_stderr=True)
        stats = extract_loudnorm_json(pass1.stderr)

        af_pass2 = (
            f"highpass=f=30,"
            f"loudnorm=I={target_lufs}:TP={true_peak}:LRA=11:"
            f"measured_I={stats['input_i']}:"
            f"measured_TP={stats['input_tp']}:"
            f"measured_LRA={stats['input_lra']}:"
            f"measured_thresh={stats['input_thresh']}:"
            f"offset={stats['target_offset']}:linear=true"
        )
        run_ffmpeg([
            "-loglevel", "error",
            "-i", str(premaster),
            "-af", af_pass2,
            "-ar", "48000",
            "-c:a", "aac", "-b:a", "256k",
            str(out),
        ])

    print(f"Mastered audio written to: {out}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--voice", required=True, help="Input voiceover/dialogue audio file")
    parser.add_argument("--music", default=None, help="Optional background music bed file")
    parser.add_argument("--out", default="output/mastered_audio.m4a", help="Output mastered audio path (.m4a)")
    parser.add_argument("--lufs", type=float, default=-14.0, help="Target integrated LUFS (default: -14.0)")
    parser.add_argument("--tp", type=float, default=-1.0, help="Target true peak dBTP (default: -1.0)")
    parser.add_argument("--music-gain", type=float, default=0.35, help="Initial music bed gain before ducking")
    args = parser.parse_args()

    mix_and_master(
        voice=pathlib.Path(args.voice),
        music=pathlib.Path(args.music) if args.music else None,
        out=pathlib.Path(args.out),
        target_lufs=args.lufs,
        true_peak=args.tp,
        music_gain=args.music_gain,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
