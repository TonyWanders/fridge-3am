#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

The joke, told by the food itself with no words: a big pink cake sits
in the middle of the fridge shelf with one fat slice already gone,
and every neighbour around it, the milk, the egg, the carrot, the
cheese and the pickle jar, has pink frosting smeared on its face.
They have all been caught mid raid by the fridge light.

The finished 1024 by 1024 picture ships in this repo as entry.png.
This program copies it to the output path using only the Python
standard library, so every run writes the same bytes.

Where the image goes: the first command-line argument wins, then the
OUTPUT_PATH environment variable, then /output/entry.png.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

DEFAULT_PATH = "/output/entry.png"
SIZE = 1024


def resolve_output_path():
    args = sys.argv[1:]
    if args:
        return Path(args[0])
    from_env = os.environ.get("OUTPUT_PATH")
    if from_env:
        return Path(from_env)
    return Path(DEFAULT_PATH)


def verify_png_dimensions(source):
    """Check the shipped file really is a SIZE x SIZE PNG.

    Reads only the first 24 bytes with the standard library: the
    8-byte PNG signature, then the IHDR chunk whose width and height
    are big-endian unsigned integers at bytes 16-19 and 20-23.
    Returns True when they match, False otherwise.
    """
    with source.open("rb") as handle:
        header = handle.read(24)
    if len(header) < 24:
        print(
            f"{source} is too short to be a PNG ({len(header)} bytes)",
            file=sys.stderr,
        )
        return False
    signature = b"\x89PNG\r\n\x1a\n"
    if header[:8] != signature:
        print(f"{source} does not start with the PNG signature", file=sys.stderr)
        return False
    if header[12:16] != b"IHDR":
        print(f"{source} has no IHDR chunk after the PNG signature", file=sys.stderr)
        return False
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (SIZE, SIZE):
        print(
            f"{source} is {width}x{height}, expected {SIZE}x{SIZE}",
            file=sys.stderr,
        )
        return False
    return True


def main():
    path = resolve_output_path()
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"missing {source}", file=sys.stderr)
        return 1
    if not verify_png_dimensions(source):
        return 1
    path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, path)
    size = path.stat().st_size
    if size > 1048576:
        print(f"image is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    print(f"wrote {SIZE}x{SIZE} PNG, {size} bytes, to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
