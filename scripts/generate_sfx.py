#!/usr/bin/env python3
"""Generate original, copyright-free procedural SFX WAV files (48 kHz) via FFmpeg."""

import argparse
import pathlib
import shutil
import subprocess
import sys


def run_ffmpeg(args: list[str]) -> None:
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\n{res.stderr}")


def generate_sfx(out_dir: pathlib.Path) -> list[pathlib.Path]:
    if not shutil.which("ffmpeg"):
        raise SystemExit("Error: ffmpeg is not installed or not on PATH.")

    out_dir.mkdir(parents=True, exist_ok=True)
    outputs: list[pathlib.Path] = []

    whoosh = out_dir / "sfx_whoosh.wav"
    run_ffmpeg([
        "-f", "lavfi",
        "-i", "anoisesrc=color=pink:duration=0.35:amplitude=0.7",
        "-af", "bandpass=f=900:w=800,afade=t=in:ss=0:d=0.14,afade=t=out:st=0.16:d=0.19",
        "-ar", "48000",
        str(whoosh),
    ])
    outputs.append(whoosh)

    sub_drop = out_dir / "sfx_sub_drop.wav"
    run_ffmpeg([
        "-f", "lavfi",
        "-i", "aevalsrc=0.8*sin(2*PI*(120*t-42.5*t*t))*exp(-3.8*t):d=1.0:s=48000",
        "-af", "lowpass=f=220",
        str(sub_drop),
    ])
    outputs.append(sub_drop)

    riser = out_dir / "sfx_riser.wav"
    run_ffmpeg([
        "-f", "lavfi",
        "-i", "anoisesrc=color=white:duration=2.0:amplitude=0.5",
        "-af", "highpass=f=400,lowpass=f=6000,afade=t=in:ss=0:d=1.95:curve=exp,afade=t=out:st=1.95:d=0.05",
        "-ar", "48000",
        str(riser),
    ])
    outputs.append(riser)

    pop = out_dir / "sfx_pop.wav"
    run_ffmpeg([
        "-f", "lavfi",
        "-i", "aevalsrc=0.7*sin(2*PI*(700+2500*t)*t)*exp(-45*t):d=0.09:s=48000",
        str(pop),
    ])
    outputs.append(pop)

    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="output/sfx", help="Output directory for generated WAV SFX")
    args = parser.parse_args()

    created = generate_sfx(pathlib.Path(args.out))
    for path in created:
        print(f"Generated: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
