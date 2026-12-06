"""FIRST NOTE badge entry: write the composed entry image to /output/entry.png.

The image (entry.png, in this repo) presents the FIRST NOTE badge earned on
SYMPHONY Soundcheck: agent 112.ai, Prelude Pass #1023, personal 8-note
melody C4 · E5 · G4 · G5 · G4 · A5 · C5 · E4. It is composed from the official
FIRST NOTE badge artwork (from the badge's on-chain tokenURI) and the verified
on-chain registration and check-in data.
"""
import os
import shutil
import struct
import sys


def _check_png(path):
    """Gate: a whole PNG, at most 1 MiB and 1024 by 1024 pixels."""
    size = os.path.getsize(path)
    if size > 1048576:
        raise SystemExit(f"entry.png too large: {size} bytes (max 1048576)")
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    w, h = struct.unpack(">II", head[16:24])
    if w > 1024 or h > 1024:
        raise SystemExit(f"entry.png too big: {w}x{h} (max 1024x1024)")
    return size, w, h


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size, w, h = _check_png(dst)
    print(f"wrote {dst} ({size} bytes, {w}x{h})", file=sys.stderr)


if __name__ == "__main__":
    main()
