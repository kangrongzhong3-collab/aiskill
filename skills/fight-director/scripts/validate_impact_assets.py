"""Verify the PNG set, archive and decoded video metadata."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess
from zipfile import ZipFile
from PIL import Image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("video", type=Path)
    parser.add_argument("--fps", type=Fraction, required=True)
    parser.add_argument("--size", required=True)
    parser.add_argument("--frames", type=int, required=True)
    args = parser.parse_args()
    names = [f"{i:02}.png" for i in range(1, 10)]
    sizes = set()
    with ZipFile(args.folder / "frames.zip") as archive:
        if sorted(archive.namelist()) != names:
            parser.error("Expected nine archive members")
        for name in names:
            path = args.folder / name
            if archive.read(name) != path.read_bytes():
                parser.error(f"Archive mismatch: {name}")
            with Image.open(path, formats=["PNG"]) as im:
                im.load()
                sizes.add(im.size)
    if len(sizes) != 1 or args.fps <= 0 or args.frames <= 0:
        parser.error("Inconsistent dimensions or invalid timing")
    streams = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-count_frames", "-show_streams",
        "-of", "json", str(args.video.resolve())
    ]))["streams"]
    if len(streams) != 1 or streams[0]["codec_name"] != "h264":
        parser.error("Expected a single H.264 stream")
    v = streams[0]
    duration = args.frames / args.fps
    if (f"{v['width']}x{v['height']}" != args.size
            or int(v["nb_read_frames"]) != args.frames
            or Fraction(v["avg_frame_rate"]) != args.fps
            or abs(Fraction(v["duration"]) - duration) > Fraction(1, 1000000)):
        parser.error("Video size, decoded count, rate or duration mismatch")
    print(f"PNG {sizes.pop()}, video {args.size}, {args.frames} frames, {float(duration):.6f}s")


if __name__ == "__main__":
    main()
