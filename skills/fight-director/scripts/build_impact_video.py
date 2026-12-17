"""Encode one silent H.264 frame per selected cell, including repeats."""
import argparse
from fractions import Fraction
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("order", nargs="+", type=int, choices=range(1, 10))
    parser.add_argument("--fps", type=Fraction, required=True)
    parser.add_argument("--size", required=True, help="WIDTHxHEIGHT")
    args = parser.parse_args()
    w, h = map(int, args.size.split("x"))
    if min(w, h, args.fps) <= 0 or w % 2 or h % 2:
        parser.error("Use positive fps and even dimensions")
    frames = [(args.folder / f"{i:02}.png").read_bytes() for i in args.order]
    subprocess.run([
        "ffmpeg", "-v", "error", "-n", "-f", "image2pipe", "-framerate",
        str(args.fps), "-c:v", "png", "-i", "pipe:0", "-an", "-vf",
        f"scale={w}:{h}:flags=lanczos:force_original_aspect_ratio=decrease,"
        f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1",
        "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", "-f", "mp4", str(args.output.resolve())
    ], input=b"".join(frames), check=True)


if __name__ == "__main__":
    main()
