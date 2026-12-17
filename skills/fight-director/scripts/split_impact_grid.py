"""Export nine equal PNG cells and a ZIP from an aligned 3x3 sheet."""
import argparse
from pathlib import Path
from zipfile import ZipFile
from PIL import Image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sheet", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--trim", type=int, default=2, help="inset per edge in pixels")
    parser.add_argument("--aspect", default="16:9")
    args = parser.parse_args()
    a, b = map(int, args.aspect.split(":"))
    with Image.open(args.sheet) as source:
        w, h = source.size
        margin = args.trim * 2
        if min(a, b) <= 0 or margin < 0:
            parser.error("Expected positive aspect and nonnegative trim")
        scale = min((w // 3 - margin) // a, (h // 3 - margin) // b)
        if scale < 1:
            parser.error("Grid too small for trim and aspect")
        cw, ch = scale * a, scale * b
        args.output.mkdir(parents=True, exist_ok=False)
        with ZipFile(args.output / "frames.zip", "x") as archive:
            for i in range(9):
                row, col = divmod(i, 3)
                x = ((2 * col + 1) * w - 3 * cw) // 6
                y = ((2 * row + 1) * h - 3 * ch) // 6
                path = args.output / f"{i+1:02}.png"
                source.crop((x, y, x + cw, y + ch)).save(path)
                archive.write(path, path.name)
    print(f"9 PNGs, {cw}x{ch}")


if __name__ == "__main__":
    main()
