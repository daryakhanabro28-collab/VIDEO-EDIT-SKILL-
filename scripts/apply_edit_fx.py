#!/usr/bin/env python3
"""Helper CLI for retention-style video editing operations via FFmpeg."""

import argparse
import pathlib
import shutil
import subprocess
import sys


def ensure_ffmpeg() -> None:
    if not shutil.which("ffmpeg"):
        raise SystemExit("Error: ffmpeg is not installed or not on PATH.")


def run_ffmpeg(args: list[str], capture: bool = False) -> subprocess.CompletedProcess[str]:
    cmd = ["ffmpeg", "-y", "-hide_banner", *args]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg failed:\n{res.stderr}")
    return res


def cmd_silence(args: argparse.Namespace) -> None:
    res = run_ffmpeg([
        "-i", args.input,
        "-af", f"silencedetect=noise={args.noise}:d={args.duration}",
        "-f", "null", "-",
    ], capture=True)
    lines = [ln for ln in res.stderr.splitlines() if "silence_" in ln]
    print("\n".join(lines) if lines else "No silent gaps detected above threshold.")


def cmd_punch_in(args: argparse.Namespace) -> None:
    out = pathlib.Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    run_ffmpeg([
        "-loglevel", "error",
        "-i", args.input,
        "-vf", f"scale=iw*{args.scale}:-1,crop={args.width}:{args.height}",
        "-c:a", "copy",
        str(out),
    ])
    print(f"Created punch-in clip: {out}")


def cmd_shake(args: argparse.Namespace) -> None:
    out = pathlib.Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    vf = (
        f"scale=iw*1.04:-1,"
        f"crop={args.width}:{args.height}:"
        f"x='(iw-{args.width})/2+if(lt(t,{args.duration}),{args.amp_x}*exp(-12*t)*sin(85*t),0)':"
        f"y='(ih-{args.height})/2+if(lt(t,{args.duration}),{args.amp_y}*exp(-12*t)*cos(95*t),0)'"
    )
    run_ffmpeg([
        "-loglevel", "error",
        "-i", args.input,
        "-vf", vf,
        "-c:a", "copy",
        str(out),
    ])
    print(f"Created shake clip: {out}")


def cmd_flash(args: argparse.Namespace) -> None:
    out = pathlib.Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    run_ffmpeg([
        "-loglevel", "error",
        "-i", args.input,
        "-vf", f"eq=brightness='if(lt(n,{args.frames}),{args.peak}*(1-n/{args.frames}),0)'",
        "-c:a", "copy",
        str(out),
    ])
    print(f"Created flash clip: {out}")


def main() -> int:
    ensure_ffmpeg()
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_sil = sub.add_parser("silence", help="Detect dead-air silence gaps")
    p_sil.add_argument("--input", required=True)
    p_sil.add_argument("--noise", default="-35dB")
    p_sil.add_argument("--duration", type=float, default=0.25)
    p_sil.set_defaults(func=cmd_silence)

    p_pi = sub.add_parser("punch-in", help="Apply centered hard punch-in scale")
    p_pi.add_argument("--input", required=True)
    p_pi.add_argument("--output", required=True)
    p_pi.add_argument("--scale", type=float, default=1.15)
    p_pi.add_argument("--width", type=int, default=1920)
    p_pi.add_argument("--height", type=int, default=1080)
    p_pi.set_defaults(func=cmd_punch_in)

    p_sh = sub.add_parser("shake", help="Apply damped impact camera shake at start of clip")
    p_sh.add_argument("--input", required=True)
    p_sh.add_argument("--output", required=True)
    p_sh.add_argument("--duration", type=float, default=0.30)
    p_sh.add_argument("--width", type=int, default=1920)
    p_sh.add_argument("--height", type=int, default=1080)
    p_sh.add_argument("--amp-x", type=float, default=14.0)
    p_sh.add_argument("--amp-y", type=float, default=10.0)
    p_sh.set_defaults(func=cmd_shake)

    p_fl = sub.add_parser("flash", help="Apply brief brightness flash pop on opening frames")
    p_fl.add_argument("--input", required=True)
    p_fl.add_argument("--output", required=True)
    p_fl.add_argument("--frames", type=int, default=10)
    p_fl.add_argument("--peak", type=float, default=0.55)
    p_fl.set_defaults(func=cmd_flash)

    args = parser.parse_args()
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
